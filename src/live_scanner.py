import os
import re
import time
import json
import requests
import streamlit as st
from pydantic import BaseModel, Field
from google import genai
from google.genai import types
from apify_client import ApifyClient


def _get_secret(name: str) -> str:
    try:
        val = st.secrets.get(name, "")
        if val:
            return str(val).strip().strip('"').strip("'")
    except Exception:
        pass

    try:
        for section in st.secrets.values():
            if hasattr(section, "get") and section.get(name):
                return str(section.get(name)).strip().strip('"').strip("'")
    except Exception:
        pass

    return os.environ.get(name, "").strip().strip('"').strip("'")


def _parse_targets(raw_query: str) -> list[str]:
    """Çoklu etiketleri ve özel karakterleri Apify formatına uygun temiz listeye çevirir."""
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


class ViralBlueprint(BaseModel):
    hook_type: str = Field(description="Maksimum 3 kelimelik kanca türü (Örn: Merak ve Şok)")
    editing_style: str = Field(description="Genel kurgu ve anlatım stili")
    estimated_cuts: int = Field(description="Video süresine ve ritmine göre tahmini sahne kesme sayısı")
    first_3s_cuts: int = Field(description="İlk 3 saniyedeki tahmini kesme sayısı (1-4 arası)")
    montage_blueprint: list[str] = Field(description="Saniye saniye kurgu dökümü ['0-3 sn: ...', '3-10 sn: ...']")
    summary_text: str = Field(description="Videonun neden viral olduğunu açıklayan kısa strateji")


def _analyze_video(client, contents):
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
                err = str(e)
                if "503" in err or "429" in err:
                    time.sleep(4)
                    continue
                if "404" in err:
                    break
                raise e
    return None


def _scrape_live_targets(
    apify: ApifyClient, platform: str, search_type: str, targets: list[str], limit: int
) -> tuple[list[dict], int]:
    # Apify'a her zaman düz list[str] gitmesini garanti altına alır
    flat_targets = []
    for item in targets:
        if isinstance(item, list):
            flat_targets.extend(re.sub(r"[^\w]", "", str(sub)) for sub in item if re.sub(r"[^\w]", "", str(sub)))
        else:
            cleaned_item = re.sub(r"[^\w]", "", str(item))
            if cleaned_item:
                flat_targets.append(cleaned_item)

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

        run = apify.actor("clockworks/free-tiktok-scraper").call(run_input=run_input, timeout_secs=150)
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
            run_input = {
                "hashtags": flat_targets,
                "resultsType": "posts",
                "resultsLimit": fetch_limit,
            }
        else:
            actor_id = "apify/instagram-profile-scraper"
            run_input = {
                "usernames": flat_targets,
                "resultsLimit": fetch_limit,
            }

        run = apify.actor(actor_id).call(run_input=run_input, timeout_secs=150)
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


def render_live_search_tab(supabase, lang_code: str = "tr"):
    labels = {
        "tr": {
            "header": "🔍 Canlı Niş & Rakip Trend Tarayıcı",
            "sub": "Tek veya birden fazla hashtag (#uzay #space #nasa) ya da rakip hesap girin; sistem videoları çekip kurgu matematiğini çıkarsın.",
            "platform": "Platform",
            "mode": "Arama Türü",
            "hashtag": "#️⃣ Hashtag / Niş (Çoklu destekli)",
            "profile": "👤 Rakip Hesap (@kullanici)",
            "query": "Aranacak Etiket(ler) veya Kullanıcı Adı",
            "niche": "Kaydedilecek Kategori Adı",
            "niche_ph": "Örn: Uzay & Bilim",
            "limit": "Analiz Edilecek Video Sayısı",
            "save_db": "Sonuçları ana veritabanına (Supabase) kaydet",
            "btn": "🚀 Canlı Taramayı Başlat",
            "no_token": "Streamlit Secrets içinde `APIFY_TOKEN` okunamadı.",
            "empty_q": "Lütfen en az bir geçerli hashtag veya kullanıcı adı girin.",
            "adapt_btn": "🎬 Stüdyoda Uyarla",
            "save_btn": "⭐ Swipe File'a Kaydet",
        },
        "en": {
            "header": "🔍 Live Niche & Competitor Scanner",
            "sub": "Enter single or multiple hashtags (#space #nasa) or competitor handles to extract second-by-second editing blueprints.",
            "platform": "Platform",
            "mode": "Search Type",
            "hashtag": "#️⃣ Hashtag / Niche (Multi-tag supported)",
            "profile": "👤 Competitor Account (@handle)",
            "query": "Target Hashtag(s) or Username",
            "niche": "Category Label to Save",
            "niche_ph": "E.g., Space & Science",
            "limit": "Videos to Analyze",
            "save_db": "Save results to main database (Supabase)",
            "btn": "🚀 Start Live Scan",
            "no_token": "`APIFY_TOKEN` could not be read from Streamlit Secrets.",
            "empty_q": "Please enter at least one valid hashtag or username.",
            "adapt_btn": "🎬 Adapt in Studio",
            "save_btn": "⭐ Save to Swipe File",
        },
        "ar": {
            "header": "🔍 ماسح الترند والمنافسين المباشر",
            "sub": "أدخل هاشتاغ واحد أو عدة هاشتاغات أو اسم حساب منافس لاستخراج مخطط المونتاج فوراً.",
            "platform": "المنصة",
            "mode": "نوع البحث",
            "hashtag": "#️⃣ هاشتاغ / مجال",
            "profile": "👤 حساب منافس",
            "query": "الهاشتاغ أو اسم المستخدم",
            "niche": "اسم الفئة للحفظ",
            "niche_ph": "مثال: الفضاء والعلوم",
            "limit": "عدد الفيديوهات للتحليل",
            "save_db": "حفظ النتائج في قاعدة البيانات الرئيسية",
            "btn": "🚀 بدء الفحص المباشر",
            "no_token": "تعذر قراءة `APIFY_TOKEN`.",
            "empty_q": "يرجى إدخال هاشتاغ أو اسم مستخدم صحيح.",
            "adapt_btn": "🎬 خصص في الاستوديو",
            "save_btn": "⭐ حفظ في المكتبة",
        },
        "hi": {
            "header": "🔍 लाइव निश और प्रतिद्वंद्वी स्कैनर",
            "sub": "एक या एक से अधिक हैशटैग या प्रतिद्वंद्वी अकाउंट दर्ज करें और तुरंत एडिटिंग ब्लूप्रिंट निकालें।",
            "platform": "प्लेटफ़ॉर्म",
            "mode": "खोज प्रकार",
            "hashtag": "#️⃣ हैशटैग / निश",
            "profile": "👤 प्रतिद्वंद्वी अकाउंट",
            "query": "हैशटैग या यूज़रनेम",
            "niche": "सेव करने के लिए श्रेणी का नाम",
            "niche_ph": "उदाहरण: स्पेस और साइंस",
            "limit": "विश्लेषण के लिए वीडियो संख्या",
            "save_db": "परिणाम मुख्य डेटाबेस में सेव करें",
            "btn": "🚀 लाइव स्कैन शुरू करें",
            "no_token": "`APIFY_TOKEN` नहीं मिला।",
            "empty_q": "कृपया कम से कम एक मान्य हैशटैग या यूज़रनेम दर्ज करें।",
            "adapt_btn": "🎬 स्टूडियो में बदलें",
            "save_btn": "⭐ Swipe File में सेव करें",
        },
    }
    t = labels.get(lang_code, labels["en"])

    st.subheader(t["header"])
    st.caption(t["sub"])

    apify_token = _get_secret("APIFY_TOKEN")
    gemini_key = _get_secret("GEMINI_API_KEY")

    if not apify_token:
        st.warning(t["no_token"])
        return

    col1, col2, col3 = st.columns([1, 1, 1.4])
    with col1:
        platform = st.selectbox(
            t["platform"],
            ["tiktok", "instagram"],
            format_func=lambda x: "TikTok" if x == "tiktok" else "Instagram Reels",
            key="live_plat",
        )
    with col2:
        mode_choice = st.selectbox(
            t["mode"],
            ["hashtag", "profile"],
            format_func=lambda x: t["hashtag"] if x == "hashtag" else t["profile"],
            key="live_mode",
        )
    with col3:
        placeholder = "örn: #uzay #space #nasa" if mode_choice == "hashtag" else "örn: alexhormozi"
        query = st.text_input(t["query"], placeholder=placeholder, key="live_query")

    parsed_targets = _parse_targets(query)
    auto_category = ", ".join(tag.capitalize() for tag in parsed_targets[:3]) if parsed_targets else ""

    st.session_state.setdefault("live_niche", "")
    if st.session_state.get("_prev_live_query", "") != query.strip():
        st.session_state["live_niche"] = auto_category
        st.session_state["_prev_live_query"] = query.strip()

    col4, col5 = st.columns([1.5, 1])
    with col4:
        niche_label = st.text_input(t["niche"], placeholder=t["niche_ph"], key="live_niche")
    with col5:
        limit = st.slider(t["limit"], min_value=2, max_value=8, value=4, key="live_limit")

    save_to_db = st.checkbox(t["save_db"], value=True, key="live_save_db")

    if st.button(t["btn"], type="primary", use_container_width=True, key="live_run_btn"):
        if not parsed_targets:
            st.error(t["empty_q"])
            return

        final_niche = niche_label.strip() or auto_category
        targets_display = ", ".join(f"#{tg}" if mode_choice == "hashtag" else f"@{tg}" for tg in parsed_targets)
        results = []
        saved_count = 0

        with st.status("Canlı tarama ve yapay zeka kurgu analizi çalışıyor...", expanded=True) as status:
            st.write(f"📡 **{platform.upper()}** üzerinden `{targets_display}` verileri çekiliyor (30-60 sn sürebilir)...")
            try:
                apify = ApifyClient(apify_token)
                raw_videos, raw_count = _scrape_live_targets(apify, platform, mode_choice, parsed_targets, limit)
            except Exception as e:
                status.update(label="Veri çekme hatası", state="error")
                st.error(f"Apify hatası: {e}")
                return

            if not raw_videos:
                status.update(label="Uygun video bulunamadı", state="error")
                if raw_count == 0:
                    st.warning("Apify bu sorgu için 0 gönderi döndürdü (Instagram geçici kısıtlama uygulamış veya hesap gizli olabilir). TikTok seçeneğini veya farklı bir etiketi deneyin.")
                else:
                    st.warning(f"Apify {raw_count} gönderi çekti ancak bunların tamamı fotoğraf/galeriydi (video/Reels bulunamadı). Farklı bir etiket deneyin.")
                return

            st.write(f"✅ **{len(raw_videos)}** video bulundu. Gemini ile saniye saniye kurgu reçetesi çıkarılıyor...")
            client = genai.Client(api_key=gemini_key)

            existing_titles = set()
            if save_to_db and supabase is not None:
                try:
                    res = supabase.table("trend_videos").select("video_title").execute()
                    existing_titles = {r["video_title"].strip().lower() for r in (res.data or []) if r.get("video_title")}
                except Exception:
                    pass

            for idx, v in enumerate(raw_videos):
                st.write(f"🎬 Video {idx+1}/{len(raw_videos)} analiz ediliyor: *{v['title'][:50]}...*")
                contents = []
                if v["cover_url"]:
                    try:
                        img_r = requests.get(v["cover_url"], timeout=6)
                        if img_r.status_code == 200:
                            contents.append(types.Part.from_bytes(data=img_r.content, mime_type="image/jpeg"))
                    except Exception:
                        pass

                prompt = (
                    f"Viral kısa video kurgu yönetmeni olarak bu {platform.upper()} içeriğini analiz et:\n"
                    f"- Kategori: {final_niche} | Süre: {v['duration']} sn | Müzik: {v['music']}\n"
                    f"- Açıklama: {v['caption'][:500]}\n"
                    f"- İstatistikler: {v['views']:,} izlenme, {v['likes']:,} beğeni\n"
                    f"İlk 3 saniye kancasını, kurgu ritmini ve saniye saniye uygulanabilir montaj planını çıkar."
                )
                contents.append(prompt)

                try:
                    ai_data = _analyze_video(client, contents)
                    if not ai_data:
                        continue

                    total_cuts = max(ai_data["estimated_cuts"], 2)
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

                    if save_to_db and supabase is not None:
                        title_key = record["video_title"].strip().lower()
                        if title_key not in existing_titles:
                            supabase.table("trend_videos").insert(record).execute()
                            existing_titles.add(title_key)
                            saved_count += 1

                    time.sleep(1.5)
                except Exception as e:
                    st.write(f"⚠️ Kayıt {idx+1} atlandı: {str(e)[:80]}")

            if saved_count > 0:
                st.cache_data.clear()

            status.update(
                label=f"Tamamlandı! {len(results)} video analiz edildi ({saved_count} yeni kayıt '{final_niche}' kategorisine eklendi).",
                state="complete",
                expanded=False,
            )

        if results:
            st.session_state["last_live_results"] = results
            st.success(f"**{len(results)}** video analiz edildi. Sol menüdeki kategori filtresinden **{final_niche}** etiketini seçerek tüm grafiklerde de görebilirsiniz.")

    for idx, item in enumerate(st.session_state.get("last_live_results", [])):
        with st.expander(f"🔥 {item['video_title'][:75]} — {item['views']:,} İzlenme ({item['outlier_score']}x Çarpan)", expanded=True):
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Kanca Türü", item["hook_type"])
            m2.metric("Toplam Kesme", f"{item['total_cuts']} kesme")
            m3.metric("İlk 3 Sn Kesme", f"{item['first_3s_cuts']} kesme")
            m4.metric("Ort. Sahne Süresi", f"{item['avg_scene_duration']} sn")

            st.markdown(f"**Kurgu Stili:** {item['editing_style']}")
            st.markdown(f"**Viralite Özeti:** {item['summary_text']}")
            st.markdown("**Saniye Saniye Montaj Reçetesi:**")
            for step in item["montage_blueprint"]:
                st.markdown(f"- {step}")

            b1, b2, b3 = st.columns([2, 2, 2])
            if b1.button(t["adapt_btn"], key=f"live_adapt_{idx}", use_container_width=True):
                st.session_state["studio_template"] = item
                st.toast(f"Format Çekim Stüdyosuna aktarıldı: {item['video_title'][:35]}...", icon="🎬")
            if b2.button(t["save_btn"], key=f"live_save_{idx}", use_container_width=True):
                st.session_state.setdefault("swipe_file", {})[f"live_{idx}_{item['video_title'][:20]}"] = item
                st.toast("Format Kütüphanesine (Swipe File) kaydedildi!", icon="⭐")
            if item.get("url"):
                b3.markdown(f"[🔗 Orijinal Videoyu Aç]({item['url']})")
