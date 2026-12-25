import os
import re
import time
import json
import uuid
import threading
import tempfile
import requests
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, Field
from supabase import create_client, Client
from google import genai
from google.genai import types
from apify_client import ApifyClient

app = FastAPI(title="TrendPulse AI — Trend Setter & Studio")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

JOBS: dict[str, dict] = {}


def get_env(name: str, default: str = "") -> str:
    return os.environ.get(name, default).strip().strip('"').strip("'")


SUPABASE_URL = get_env("SUPABASE_URL").rstrip("/")
SUPABASE_KEY = get_env("SUPABASE_KEY")
GEMINI_API_KEY = get_env("GEMINI_API_KEY")
APIFY_TOKEN = get_env("APIFY_TOKEN") or get_env("APIFY_API_TOKEN")

supabase: Client | None = (
    create_client(SUPABASE_URL, SUPABASE_KEY) if (SUPABASE_URL and SUPABASE_KEY) else None
)


class ViralBlueprint(BaseModel):
    hook_type: str = Field(description="Maksimum 3 kelimelik kanca türü (Örn: Merak ve Şok)")
    editing_style: str = Field(description="Genel kurgu ve anlatım stili")
    estimated_cuts: int = Field(description="Video süresine ve ritmine göre tahmini sahne kesme sayısı")
    first_3s_cuts: int = Field(description="İlk 3 saniyedeki tahmini kesme sayısı (1-4 arası)")
    montage_blueprint: list[str] = Field(description="Saniye saniye kurgu dökümü ['0-3 sn: ...', '3-10 sn: ...']")
    summary_text: str = Field(description="Videonun neden viral olduğunu açıklayan kısa strateji")


class StudioBlueprint(BaseModel):
    production_guide: str = Field(
        description="Markdown formatted guide with 3 first-3-second hook variations and a second-by-second shot/cut table"
    )
    teleprompter_script: str = Field(
        description="Only clean spoken voiceover lines separated by short paragraphs ready for a teleprompter, without brackets or stage directions"
    )


class StudioRequest(BaseModel):
    topic: str
    duration: str = "25 sn"
    lang_prompt: str = "Yanıtı tamamen Türkçe olarak yaz."
    template: dict | None = None
    top_patterns: list[dict] = []


class HookAuditRequest(BaseModel):
    hook_text: str
    winning_hook: str
    bench_f3: float
    lang_prompt: str = "Yanıtı tamamen Türkçe olarak yaz."


class LiveScanRequest(BaseModel):
    platform: str = "tiktok"
    search_type: str = "hashtag"
    query: str
    niche_label: str = ""
    limit: int = 4
    save_to_db: bool = True


def generate_safe_ai(client, contents, config=None):
    models_to_try = ["gemini-3.8-flash", "gemini-3.6-flash", "gemini-3.5-flash-lite", "gemini-2.5-flash"]
    last_err = None
    for m in models_to_try:
        for _ in range(2):
            try:
                if config:
                    return client.models.generate_content(model=m, contents=contents, config=config)
                return client.models.generate_content(model=m, contents=contents)
            except Exception as e:
                last_err = e
                err_str = str(e).lower()
                if "404" in err_str or "not found" in err_str:
                    break
                time.sleep(1.5)
    raise last_err


def _parse_targets(raw_query: str) -> list[str]:
    tokens = re.split(r"[\s,;]+", str(raw_query or "").strip())
    cleaned = []
    for tok in tokens:
        t_clean = re.sub(r"[^\w]", "", tok)
        if t_clean and t_clean not in cleaned:
            cleaned.append(t_clean)
    return cleaned


def _extract_dataset_id(run) -> str | None:
    if not run:
        return None
    if isinstance(run, dict):
        return run.get("defaultDatasetId") or run.get("default_dataset_id")
    return getattr(run, "default_dataset_id", None) or getattr(run, "defaultDatasetId", None)


def _scrape_live_targets(
    apify: ApifyClient, platform: str, search_type: str, targets: list[str], limit: int
) -> tuple[list[dict], int]:
    flat_targets = [re.sub(r"[^\w]", "", str(item)) for item in targets if re.sub(r"[^\w]", "", str(item))]
    if not flat_targets:
        return [], 0

    normalized = []
    raw_count = 0

    if platform == "tiktok":
        run_input = {
            "resultsPerPage": max(12, limit * 3),
            "shouldDownloadVideos": False,
            "shouldDownloadCovers": False,
        }
        if search_type == "hashtag":
            run_input["hashtags"] = flat_targets
        else:
            run_input["profiles"] = flat_targets

        run = apify.actor("clockworks/free-tiktok-scraper").call(run_input=run_input)
        dataset_id = _extract_dataset_id(run)
        if not dataset_id:
            return [], 0
        raw_items = list(apify.dataset(dataset_id).iterate_items())
        raw_count = len(raw_items)

        for idx, item in enumerate(raw_items):
            stats = item.get("stats") or {}
            views = int(item.get("playCount") or stats.get("playCount") or 0)
            if views < 500:
                continue
            author_meta = item.get("authorMeta") or item.get("author") or {}
            followers = max(int(author_meta.get("fans") or author_meta.get("followers") or 1000), 1)
            caption = item.get("text") or item.get("desc") or ""
            video_meta = item.get("videoMeta") or item.get("video") or {}
            music_meta = item.get("musicMeta") or item.get("music") or {}

            normalized.append({
                "platform": "tiktok",
                "title": (caption or f"#{flat_targets[0]} TikTok #{idx+1}")[:120],
                "caption": caption,
                "views": views,
                "likes": int(item.get("diggCount") or stats.get("diggCount") or 0),
                "saves": int(item.get("collectCount") or stats.get("collectCount") or 0),
                "outlier_score": round(views / followers, 2),
                "duration": max(int(video_meta.get("duration") or 15), 5),
                "music": music_meta.get("musicName") or music_meta.get("title") or "Orijinal Ses",
                "cover_url": video_meta.get("coverUrl") or video_meta.get("cover"),
                "url": item.get("webVideoUrl") or "",
            })
            if len(normalized) >= limit:
                break
    else:
        fetch_limit = max(24, limit * 6)
        if search_type == "hashtag":
            actor_id = "apify/instagram-hashtag-scraper"
            run_input = {"hashtags": flat_targets, "resultsType": "posts", "resultsLimit": fetch_limit}
        else:
            actor_id = "apify/instagram-profile-scraper"
            run_input = {"usernames": flat_targets, "resultsLimit": fetch_limit}

        run = apify.actor(actor_id).call(run_input=run_input)
        dataset_id = _extract_dataset_id(run)
        if not dataset_id:
            return [], 0
        raw_items = list(apify.dataset(dataset_id).iterate_items())

        flattened_items = []
        for item in raw_items:
            if isinstance(item.get("latestPosts"), list):
                prof_followers = max(int(item.get("followersCount") or 2500), 1)
                for post in item["latestPosts"]:
                    post["_profile_followers"] = prof_followers
                    flattened_items.append(post)
            else:
                flattened_items.append(item)

        raw_count = len(flattened_items)

        for idx, item in enumerate(flattened_items):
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
            views = raw_views if raw_views > 0 else (likes * 15 if likes > 0 else 15000)

            followers = max(int(item.get("_profile_followers") or 2500), 1)
            caption = item.get("caption") or ""
            duration = max(int(float(item.get("videoDuration") or 15)), 5)
            music_info = item.get("musicInfo") or {}
            music_name = music_info.get("song_name") or music_info.get("artist_name") or "Reels Trend Ses"

            normalized.append({
                "platform": "instagram",
                "title": (caption or f"#{flat_targets[0]} Reels #{idx+1}")[:120],
                "caption": caption,
                "views": views,
                "likes": likes,
                "saves": comments,
                "outlier_score": round(views / followers, 2),
                "duration": duration,
                "music": music_name,
                "cover_url": item.get("displayUrl"),
                "url": item.get("url") or "",
            })
            if len(normalized) >= limit:
                break

    return normalized, raw_count


def _studio_worker(job_id: str, req: StudioRequest):
    try:
        client = genai.Client(api_key=GEMINI_API_KEY)
        tpl = req.template
        if tpl:
            ref_block = (
                f"Adapt this exact proven viral template:\n"
                f"- Reference Hook Type: {tpl.get('hook_type')}\n"
                f"- Reference Style: {tpl.get('editing_style')}\n"
                f"- Reference Pace: {tpl.get('avg_scene_duration')}s per cut, {tpl.get('first_3s_cuts')} cuts in first 3s\n"
                f"- Reference Blueprint: {tpl.get('montage_blueprint')}\n"
                f"- Why it went viral: {tpl.get('summary_text')}\n"
            )
        else:
            patterns_str = "\n".join(
                f"- Hook: {p.get('hook')} | Pace: {p.get('pace')}s | Strategy: {p.get('strategy')}"
                for p in req.top_patterns[:4]
            )
            ref_block = f"Use our top breakout radar patterns:\n{patterns_str}\n"

        studio_prompt = (
            f"{ref_block}\n"
            f"Creator Topic: '{req.topic}' | Target Length: {req.duration}.\n"
            f"1) production_guide: Markdown formatted guide containing 3 scroll-stopping first-3-second hook variations "
            f"(spoken + on-screen text) and a second-by-second camera angle / B-roll / cut table.\n"
            f"2) teleprompter_script: Only clean spoken voiceover lines separated by short paragraphs ready to read aloud "
            f"on a teleprompter (no stage directions or brackets).\n"
            f"{req.lang_prompt}"
        )

        ai_resp = generate_safe_ai(
            client,
            studio_prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=StudioBlueprint,
                temperature=0.4,
            ),
        )
        parsed = json.loads(ai_resp.text)
        JOBS[job_id] = {
            "status": "done",
            "production_guide": parsed.get("production_guide", ""),
            "teleprompter_script": parsed.get("teleprompter_script", ""),
        }
    except Exception as e:
        JOBS[job_id] = {"status": "error", "error": str(e)}


def _video_audit_worker(
    job_id: str, tmp_path: str, winning_pace: float, winning_first3: float, winning_hook: str, lang_prompt: str
):
    try:
        client = genai.Client(api_key=GEMINI_API_KEY)
        JOBS[job_id]["message"] = "🎥 Video Gemini'ye yükleniyor..."
        g_file = client.files.upload(file=tmp_path)
        while g_file.state.name == "PROCESSING":
            time.sleep(1.5)
            g_file = client.files.get(name=g_file.name)

        JOBS[job_id]["message"] = "✂️ Kurgu hızı ve ilk 3 saniye kancası analiz ediliyor..."
        audit_prompt = (
            f"Act as an elite viral short-form video editor. Watch and audit this uploaded video. "
            f"Compare its pacing directly against our winning niche competitors: "
            f"avg scene duration = {winning_pace:.2f}s, first 3s cuts = {winning_first3:.1f}, top hook = '{winning_hook}'. "
            f"Provide: 1) Estimated Cut Count & Avg Scene Duration vs Competitors, 2) Virality Score out of 100, "
            f"3) First 3-second hook diagnostic, and 4) Exact timestamps to add cuts, zooms, or B-roll. "
            f"{lang_prompt}"
        )
        audit_resp = generate_safe_ai(client, [g_file, audit_prompt])
        try:
            client.files.delete(name=g_file.name)
        except Exception:
            pass
        JOBS[job_id] = {"status": "done", "report": audit_resp.text}
    except Exception as e:
        JOBS[job_id] = {"status": "error", "error": str(e)}
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


def _live_scan_worker(job_id: str, req: LiveScanRequest, parsed_targets: list[str], final_niche: str):
    try:
        JOBS[job_id]["message"] = f"📡 {req.platform.upper()} üzerinden videolar çekiliyor (Apify)..."
        apify = ApifyClient(APIFY_TOKEN)
        raw_videos, raw_count = _scrape_live_targets(
            apify, req.platform, req.search_type, parsed_targets, req.limit
        )
    except Exception as e:
        JOBS[job_id] = {"status": "error", "error": f"Apify hatası: {e}"}
        return

    if not raw_videos:
        msg = (
            "Apify 0 gönderi döndürdü (Instagram geçici kısıtlama uygulamış veya hesap gizli olabilir)."
            if raw_count == 0
            else f"Apify {raw_count} gönderi çekti ancak video/Reels bulunamadı."
        )
        JOBS[job_id] = {"status": "error", "error": msg}
        return

    client = genai.Client(api_key=GEMINI_API_KEY)
    existing_titles = set()
    if req.save_to_db and supabase is not None:
        try:
            res = supabase.table("trend_videos").select("video_title").execute()
            existing_titles = {r["video_title"].strip().lower() for r in (res.data or []) if r.get("video_title")}
        except Exception:
            pass

    results = []
    saved_count = 0
    total_vids = len(raw_videos)

    for idx, v in enumerate(raw_videos):
        JOBS[job_id]["message"] = f"🎬 Video {idx+1}/{total_vids} analiz ediliyor: {v['title'][:45]}..."
        contents = []
        if v.get("cover_url"):
            try:
                img_r = requests.get(v["cover_url"], timeout=6)
                if img_r.status_code == 200:
                    contents.append(types.Part.from_bytes(data=img_r.content, mime_type="image/jpeg"))
            except Exception:
                pass

        prompt = (
            f"Viral kısa video kurgu yönetmeni olarak bu {req.platform.upper()} içeriğini analiz et:\n"
            f"- Kategori: {final_niche} | Süre: {v['duration']} sn | Müzik: {v['music']}\n"
            f"- Açıklama: {v['caption'][:500]}\n"
            f"- İstatistikler: {v['views']:,} izlenme, {v['likes']:,} beğeni\n"
            f"İlk 3 saniye kancasını, kurgu ritmini ve saniye saniye uygulanabilir montaj planını çıkar."
        )
        contents.append(prompt)

        try:
            ai_resp = generate_safe_ai(
                client,
                contents,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=ViralBlueprint,
                    temperature=0.25,
                ),
            )
            ai_data = json.loads(ai_resp.text)
            total_cuts = max(int(ai_data["estimated_cuts"]), 2)
            avg_scene = round(v["duration"] / total_cuts, 2)

            record = {
                "platform": v["platform"],
                "niche": final_niche,
                "video_title": v["title"],
                "views": v["views"],
                "outlier_score": v["outlier_score"],
                "total_cuts": total_cuts,
                "avg_scene_duration": avg_scene,
                "first_3s_cuts": ai_data["first_3s_cuts"],
                "hook_type": ai_data["hook_type"],
                "editing_style": ai_data["editing_style"],
                "montage_blueprint": ai_data["montage_blueprint"],
                "summary_text": ai_data["summary_text"],
            }
            results.append({**record, "url": v["url"], "duration": v["duration"]})

            if req.save_to_db and supabase is not None:
                title_key = record["video_title"].strip().lower()
                if title_key not in existing_titles:
                    supabase.table("trend_videos").insert(record).execute()
                    existing_titles.add(title_key)
                    saved_count += 1

            time.sleep(0.8)
        except Exception:
            continue

    JOBS[job_id] = {
        "status": "done",
        "results": results,
        "saved_count": saved_count,
        "niche": final_niche,
    }


@app.get("/")
def serve_home():
    return FileResponse("static/index.html")


@app.get("/api/jobs/{job_id}")
def get_job_status(job_id: str):
    job = JOBS.get(job_id)
    if not job:
        return JSONResponse({"status": "error", "error": "İşlem oturumu bulunamadı."}, status_code=404)
    return job


@app.get("/api/data")
def get_trend_data():
    if supabase is None:
        return JSONResponse({"videos": [], "error": "SUPABASE_URL or SUPABASE_KEY missing"}, status_code=500)
    try:
        response = supabase.table("trend_videos").select("*").order("created_at", desc=True).execute()
        rows = response.data or []
        seen = set()
        deduped = []
        for r in rows:
            key = (str(r.get("platform", "")).lower(), str(r.get("video_title", "")).strip().lower())
            if key not in seen:
                seen.add(key)
                deduped.append(r)
        return {"videos": deduped}
    except Exception as e:
        return JSONResponse({"videos": [], "error": str(e)}, status_code=500)


@app.post("/api/studio/generate")
def start_studio_script(req: StudioRequest):
    if not GEMINI_API_KEY:
        return JSONResponse({"error": "GEMINI_API_KEY eksik."}, status_code=500)
    job_id = str(uuid.uuid4())
    JOBS[job_id] = {"status": "running"}
    threading.Thread(target=_studio_worker, args=(job_id, req), daemon=True).start()
    return {"job_id": job_id, "status": "running"}


@app.post("/api/audit/hook")
def audit_hook(req: HookAuditRequest):
    if not GEMINI_API_KEY:
        return JSONResponse({"error": "GEMINI_API_KEY eksik."}, status_code=500)
    try:
        client = genai.Client(api_key=GEMINI_API_KEY)
        prompt = (
            f"Analyze this short-form video opening hook: '{req.hook_text}'. "
            f"Our niche's top performing hook style is '{req.winning_hook}' with {req.bench_f3} cuts in the first 3 seconds. "
            f"Critique why this hook might lose viewers and rewrite 3 stronger hooks for the exact same topic. "
            f"{req.lang_prompt}"
        )
        resp = generate_safe_ai(client, prompt)
        return {"feedback": resp.text}
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=503)


@app.post("/api/audit/video")
async def start_video_audit(
    file: UploadFile = File(...),
    winning_pace: float = Form(2.5),
    winning_first3: float = Form(2.0),
    winning_hook: str = Form("Curiosity & Shock"),
    lang_prompt: str = Form("Yanıtı tamamen Türkçe olarak yaz."),
):
    if not GEMINI_API_KEY:
        return JSONResponse({"error": "GEMINI_API_KEY eksik."}, status_code=500)

    suffix = os.path.splitext(file.filename or "video.mp4")[1] or ".mp4"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        content = await file.read()
        tmp.write(content)
        tmp_path = tmp.name

    job_id = str(uuid.uuid4())
    JOBS[job_id] = {"status": "running", "message": "🎥 Video işleniyor..."}
    threading.Thread(
        target=_video_audit_worker,
        args=(job_id, tmp_path, winning_pace, winning_first3, winning_hook, lang_prompt),
        daemon=True,
    ).start()
    return {"job_id": job_id, "status": "running"}


@app.post("/api/live-scan")
def start_live_scan(req: LiveScanRequest):
    if not APIFY_TOKEN:
        return JSONResponse({"error": "APIFY_TOKEN ortam değişkeni eksik."}, status_code=500)
    if not GEMINI_API_KEY:
        return JSONResponse({"error": "GEMINI_API_KEY ortam değişkeni eksik."}, status_code=500)

    parsed_targets = _parse_targets(req.query)
    if not parsed_targets:
        return JSONResponse({"error": "Geçerli bir hashtag veya kullanıcı adı girin."}, status_code=400)

    auto_category = ", ".join(tag.capitalize() for tag in parsed_targets[:3])
    final_niche = req.niche_label.strip() or auto_category

    job_id = str(uuid.uuid4())
    JOBS[job_id] = {"status": "running", "message": "📡 Canlı tarama başlatılıyor..."}
    threading.Thread(
        target=_live_scan_worker,
        args=(job_id, req, parsed_targets, final_niche),
        daemon=True,
    ).start()
    return {"job_id": job_id, "status": "running"}
