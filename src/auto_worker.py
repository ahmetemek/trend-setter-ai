import os
import sys
import time
import json
import random
import requests
from pydantic import BaseModel, Field
from google import genai
from google.genai import types
from supabase import create_client, Client
from apify_client import ApifyClient


def get_clean_env(name: str) -> str:
    val = os.environ.get(name, "").strip().strip('"').strip("'")
    if not val:
        print(f"[KRİTİK HATA] '{name}' bulunamadı! GitHub Settings > Secrets > Actions > Repository secrets altına ekleyin.")
        sys.exit(1)
    return val


GEMINI_API_KEY = get_clean_env("GEMINI_API_KEY")
SUPABASE_URL = get_clean_env("SUPABASE_URL").rstrip("/")
SUPABASE_KEY = get_clean_env("SUPABASE_KEY")
APIFY_TOKEN = get_clean_env("APIFY_TOKEN")

# Paneldeki 4 ana kategori bozulmadan her saat farklı alt etiketlerden taze video çeker
NICHES = [
    ("aitools", "Yapay Zeka"),
    ("chatgpt", "Yapay Zeka"),
    ("aihacks", "Yapay Zeka"),
    ("artificialintelligence", "Yapay Zeka"),
    ("ecommerce", "E-Ticaret"),
    ("dropshipping", "E-Ticaret"),
    ("shopify", "E-Ticaret"),
    ("amazonfba", "E-Ticaret"),
    ("business", "Girişimcilik"),
    ("entrepreneur", "Girişimcilik"),
    ("startup", "Girişimcilik"),
    ("sidehustle", "Girişimcilik"),
    ("motivation", "Kişisel Gelişim"),
    ("mindset", "Kişisel Gelişim"),
    ("selfimprovement", "Kişisel Gelişim"),
    ("productivity", "Kişisel Gelişim"),
]


class ViralBlueprint(BaseModel):
    hook_type: str = Field(description="Maksimum 3 kelimelik kanca türü (Örn: Merak ve Şok)")
    editing_style: str = Field(description="Genel kurgu ve anlatım stili")
    estimated_cuts: int = Field(description="Video süresine ve ritmine göre tahmini sahne kesme sayısı")
    first_3s_cuts: int = Field(description="İlk 3 saniyedeki tahmini kesme sayısı (1-4 arası)")
    montage_blueprint: list[str] = Field(description="Saniye saniye kurgu dökümü ['0-3 sn: ...', '3-10 sn: ...']")
    summary_text: str = Field(description="Videonun neden viral olduğunu açıklayan kısa strateji")


def analyze_with_fallback(client, contents):
    for model_name in ["gemini-3.8-flash", "gemini-3.6-flash", "gemini-3.5-flash-lite", "gemini-2.5-flash"]:
        for _ in range(2):
            try:
                resp = client.models.generate_content(
                    model=model_name,
                    contents=contents,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=ViralBlueprint,
                        temperature=0.25,
                    ),
                )
                return json.loads(resp.text)
            except Exception as e:
                err_msg = str(e)
                if "503" in err_msg or "429" in err_msg:
                    time.sleep(4)
                    continue
                if "404" in err_msg:
                    break
                raise e
    return None


def get_existing_titles(supabase: Client) -> set[str]:
    try:
        res = supabase.table("trend_videos").select("video_title").execute()
        return {row["video_title"].strip().lower() for row in (res.data or []) if row.get("video_title")}
    except Exception as e:
        print(f"[UYARI] Mevcut başlıklar okunamadı: {str(e)[:60]}")
        return set()


def _extract_dataset_id(run) -> str | None:
    if not run:
        return None
    if isinstance(run, dict):
        return run.get("defaultDatasetId") or run.get("default_dataset_id")
    return getattr(run, "default_dataset_id", None) or getattr(run, "defaultDatasetId", None)


def fetch_tiktok_items(apify: ApifyClient, hashtag: str, limit: int = 6) -> list[dict]:
    run = apify.actor("clockworks/free-tiktok-scraper").call(
        run_input={
            "hashtags": [hashtag],
            "resultsPerPage": limit * 2,
            "shouldDownloadVideos": False,
            "shouldDownloadCovers": False,
        }
    )
    dataset_id = _extract_dataset_id(run)
    if not dataset_id:
        return []

    raw_items = list(apify.dataset(dataset_id).iterate_items())
    normalized = []
    for idx, item in enumerate(raw_items):
        stats = item.get("stats") or {}
        views = int(item.get("playCount") or stats.get("playCount") or 0)
        if views < 10000:
            continue
        author_meta = item.get("authorMeta") or item.get("author") or {}
        followers = max(int(author_meta.get("fans") or author_meta.get("followers") or 1000), 1)
        caption = item.get("text") or item.get("desc") or ""
        video_meta = item.get("videoMeta") or item.get("video") or {}
        music_meta = item.get("musicMeta") or item.get("music") or {}

        normalized.append({
            "platform": "tiktok",
            "title": (caption or f"#{hashtag} TikTok Viral #{idx+1}")[:120],
            "caption": caption,
            "views": views,
            "likes": int(item.get("diggCount") or stats.get("diggCount") or 0),
            "saves": int(item.get("collectCount") or stats.get("collectCount") or 0),
            "shares": int(item.get("shareCount") or stats.get("shareCount") or 0),
            "outlier_score": round(views / followers, 2),
            "duration": max(int(video_meta.get("duration") or 15), 5),
            "music": music_meta.get("musicName") or music_meta.get("title") or "Orijinal Ses",
            "cover_url": video_meta.get("coverUrl") or video_meta.get("cover"),
        })
        if len(normalized) >= limit:
            break
    return normalized


def fetch_instagram_items(apify: ApifyClient, hashtag: str, limit: int = 24) -> list[dict]:
    run = apify.actor("apify/instagram-hashtag-scraper").call(
        run_input={
            "hashtags": [hashtag],
            "resultsType": "posts",
            "resultsLimit": limit,
        }
    )
    dataset_id = _extract_dataset_id(run)
    if not dataset_id:
        return []

    raw_items = list(apify.dataset(dataset_id).iterate_items())
    normalized = []
    for idx, item in enumerate(raw_items):
        is_video = (
            item.get("type") in ("Video", "Reel")
            or item.get("productType") == "clips"
            or bool(item.get("isVideo"))
            or bool(
                item.get("videoUrl")
                or item.get("videoViewCount")
                or item.get("videoPlayCount")
                or item.get("videoDuration")
            )
        )
        if not is_video:
            continue

        likes = max(int(item.get("likesCount") or 0), 0)
        comments = max(int(item.get("commentsCount") or 0), 0)
        raw_views = int(item.get("videoViewCount") or item.get("videoPlayCount") or 0)
        views = raw_views if raw_views > 0 else (likes * 15 if likes > 0 else 18500)

        caption = item.get("caption") or ""
        duration = max(int(float(item.get("videoDuration") or 15)), 5)
        outlier_score = round(views / 2500, 2)
        music_info = item.get("musicInfo") or {}
        music_name = music_info.get("song_name") or music_info.get("artist_name") or "Reels Trend Ses"

        normalized.append({
            "platform": "instagram",
            "title": (caption or f"#{hashtag} Reels Viral #{idx+1}")[:120],
            "caption": caption,
            "views": views,
            "likes": likes,
            "saves": comments,
            "shares": comments,
            "outlier_score": outlier_score,
            "duration": duration,
            "music": music_name,
            "cover_url": item.get("displayUrl"),
        })
        if len(normalized) >= 5:
            break
    return normalized


def process_batch(items: list[dict], niche_label: str, existing_titles: set[str], client, supabase: Client) -> int:
    added = 0
    for idx, data in enumerate(items):
        title_key = data["title"].strip().lower()
        if title_key in existing_titles:
            print(f"  [MEVCUT] {data['platform'].upper()} | {data['title'][:40]}...")
            continue

        contents = []
        if data["cover_url"]:
            try:
                img_resp = requests.get(data["cover_url"], timeout=6)
                if img_resp.status_code == 200:
                    contents.append(types.Part.from_bytes(data=img_resp.content, mime_type="image/jpeg"))
            except Exception:
                pass

        prompt = (
            f"Viral kısa video kurgu yönetmeni olarak bu {data['platform'].upper()} içeriğini analiz et:\n"
            f"- Niş: {niche_label} | Süre: {data['duration']} sn | Müzik: {data['music']}\n"
            f"- Açıklama: {data['caption'][:500]}\n"
            f"- İstatistikler: {data['views']:,} izlenme, {data['likes']:,} beğeni, {data['saves']:,} etkileşim\n"
            f"İlk 3 saniye kancasını, kurgu ritmini ve saniye saniye uygulanabilir montaj planını çıkar."
        )
        contents.append(prompt)

        try:
            ai_data = analyze_with_fallback(client, contents)
            if not ai_data:
                continue

            total_cuts = max(ai_data["estimated_cuts"], 2)
            avg_scene_duration = round(data["duration"] / total_cuts, 2)

            supabase.table("trend_videos").insert({
                "platform": data["platform"],
                "niche": niche_label,
                "video_title": data["title"],
                "views": data["views"],
                "outlier_score": data["outlier_score"],
                "total_cuts": total_cuts,
                "avg_scene_duration": avg_scene_duration,
                "first_3s_cuts": ai_data["first_3s_cuts"],
                "hook_type": ai_data["hook_type"],
                "editing_style": ai_data["editing_style"],
                "montage_blueprint": ai_data["montage_blueprint"],
                "summary_text": ai_data["summary_text"],
            }).execute()

            existing_titles.add(title_key)
            added += 1
            print(f"  [OK] {data['platform'].upper()} | {data['title'][:38]}... ({data['views']:,} izlenme)")
            time.sleep(1.5)
        except Exception as e:
            print(f"  [ATLANDI] {data['platform'].upper()} Kayıt {idx+1}: {str(e)[:80]}")
    return added


def run_autonomous_worker():
    start_ts = time.time()
    hashtag, niche_label = random.choice(NICHES)
    print(f"[1/4] #{hashtag} ({niche_label}) için TikTok ve Instagram Reels taraması başlıyor...")

    apify = ApifyClient(APIFY_TOKEN)
    client = genai.Client(api_key=GEMINI_API_KEY)
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
    existing_titles = get_existing_titles(supabase)

    all_items = []
    errors = []

    try:
        tt_items = fetch_tiktok_items(apify, hashtag, limit=6)
        print(f"[2/4] TikTok: {len(tt_items)} uygun video bulundu ({int(time.time() - start_ts)} sn).")
        all_items.extend(tt_items)
    except Exception as e:
        err_str = f"TikTok taraması atlandı: {str(e)[:160]}"
        print(f"[UYARI] {err_str}")
        errors.append(err_str)

    try:
        ig_items = fetch_instagram_items(apify, hashtag, limit=24)
        print(f"[3/4] Instagram Reels: {len(ig_items)} uygun video bulundu ({int(time.time() - start_ts)} sn).")
        all_items.extend(ig_items)
    except Exception as e:
        err_str = f"Instagram Reels taraması atlandı: {str(e)[:160]}"
        print(f"[UYARI] {err_str}")
        errors.append(err_str)

    if len(errors) == 2 and not all_items:
        print("[KRİTİK HATA] Her iki platform taraması da başarısız oldu!")
        sys.exit(1)

    total_added = process_batch(all_items, niche_label, existing_titles, client, supabase)
    print(f"[4/4] Tamamlandı! Veritabanına {total_added} yeni benzersiz analiz eklendi (Toplam süre: {int(time.time() - start_ts)} sn).")


if __name__ == "__main__":
    run_autonomous_worker()
