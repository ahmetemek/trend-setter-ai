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

NICHES = [
    ("aitools", "Yapay Zeka"),
    ("ecommerce", "E-Ticaret"),
    ("business", "Girişimcilik"),
    ("motivation", "Kişisel Gelişim")
]

class ViralBlueprint(BaseModel):
    hook_type: str = Field(description="Maksimum 3 kelimelik kanca türü (Örn: Merak ve Şok)")
    editing_style: str = Field(description="Genel kurgu ve anlatım stili")
    estimated_cuts: int = Field(description="Video süresine ve ritmine göre tahmini sahne kesme sayısı")
    first_3s_cuts: int = Field(description="İlk 3 saniyedeki tahmini kesme sayısı (1-4 arası)")
    montage_blueprint: list[str] = Field(description="Saniye saniye kurgu dökümü ['0-3 sn: ...', '3-10 sn: ...']")
    summary_text: str = Field(description="Videonun neden viral olduğunu açıklayan kısa strateji")

def analyze_with_fallback(client, contents):
    for model_name in ["gemini-3.8-flash", "gemini-2.5-flash", "gemini-2.5-flash-lite"]:
        for attempt in range(2):
            try:
                resp = client.models.generate_content(
                    model=model_name,
                    contents=contents,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=ViralBlueprint,
                        temperature=0.25
                    )
                )
                return json.loads(resp.text)
            except Exception as e:
                err_msg = str(e)
                if "503" in err_msg or "429" in err_msg:
                    time.sleep(5)
                    continue
                if "404" in err_msg:
                    break
                raise e
    return None

def run_autonomous_worker():
    hashtag, niche_label = random.choice(NICHES)
    print(f"[1/3] Apify üzerinden #{hashtag} ({niche_label}) trendleri çekiliyor...")

    apify = ApifyClient(APIFY_TOKEN)
    run = apify.actor("clockworks/free-tiktok-scraper").call(
        run_input={
            "hashtags": [hashtag],
            "resultsPerPage": 8,
            "shouldDownloadVideos": False,
            "shouldDownloadCovers": False
        },
        timeout_secs=240
    )
    items = list(apify.dataset(run.default_dataset_id).iterate_items())
    print(f"[2/3] {len(items)} video verisi alındı. Gemini & Supabase işleniyor...")

    client = genai.Client(api_key=GEMINI_API_KEY)
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

    added = 0
    for idx, item in enumerate(items[:8]):
        views = item.get("playCount", 0)
        if views < 10000:
            continue

        followers = max(item.get("authorMeta", {}).get("fans", 1000), 1)
        outlier_score = round(views / followers, 2)
        duration = max(item.get("videoMeta", {}).get("duration", 15), 5)
        title = (item.get("text") or f"#{hashtag} Viral #{idx+1}")[:120]
        caption = item.get("text") or ""
        likes = item.get("diggCount", 0)
        shares = item.get("shareCount", 0)
        saves = item.get("collectCount", 0)
        music = item.get("musicMeta", {}).get("musicName", "Orijinal Ses")

        contents = []
        cover_url = item.get("videoMeta", {}).get("coverUrl")
        if cover_url:
            try:
                img_resp = requests.get(cover_url, timeout=6)
                if img_resp.status_code == 200:
                    contents.append(types.Part.from_bytes(data=img_resp.content, mime_type="image/jpeg"))
            except Exception:
                pass

        prompt = (
            f"Viral kısa video kurgu yönetmeni olarak bu TikTok içeriğini analiz et:\n"
            f"- Niş: {niche_label} | Süre: {duration} sn | Müzik: {music}\n"
            f"- Açıklama: {caption[:500]}\n"
            f"- İstatistikler: {views:,} izlenme, {likes:,} beğeni, {saves:,} kaydetme, {shares:,} paylaşım\n"
            f"İlk 3 saniye kancasını, kurgu ritmini ve saniye saniye uygulanabilir montaj planını çıkar."
        )
        contents.append(prompt)

        try:
            ai_data = analyze_with_fallback(client, contents)
            if not ai_data:
                continue

            total_cuts = max(ai_data["estimated_cuts"], 2)
            avg_scene_duration = round(duration / total_cuts, 2)

            supabase.table("trend_videos").insert({
                "platform": "tiktok",
                "niche": niche_label,
                "video_title": title,
                "views": views,
                "outlier_score": outlier_score,
                "total_cuts": total_cuts,
                "avg_scene_duration": avg_scene_duration,
                "first_3s_cuts": ai_data["first_3s_cuts"],
                "hook_type": ai_data["hook_type"],
                "editing_style": ai_data["editing_style"],
                "montage_blueprint": ai_data["montage_blueprint"],
                "summary_text": ai_data["summary_text"]
            }).execute()
            added += 1
            print(f"  [OK] {title[:42]}... ({views:,} izlenme)")
            time.sleep(3)
        except Exception as e:
            print(f"  [ATLANDI] Kayıt {idx+1}: {str(e)[:80]}")

    print(f"[3/3] Tamamlandı! Veritabanına {added} yeni viral analiz eklendi.")

if __name__ == "__main__":
    run_autonomous_worker()
