import os
import time
import tempfile
import streamlit as st
import pandas as pd
import plotly.express as px
from supabase import create_client, Client
from google import genai
from scenedetect import open_video, SceneManager
from scenedetect.detectors import ContentDetector

# 1. Sayfa Yapılandırması
st.set_page_config(page_title="TrendPulse AI", page_icon="⚡", layout="wide", initial_sidebar_state="expanded")

# 2. Çoklu Dil Sözlüğü (Sıfır Kasma - Anlık Geçiş)
TRANSLATIONS = {
    "Türkçe": {
        "dir": "ltr",
        "title": "⚡ TrendPulse AI — Viral Kurgu & Trend Motoru",
        "subtitle": "TikTok ve Reels videolarının kurgu hızı, ilk 3 saniye kancası ve viralite matematiği",
        "filters": "Filtreler",
        "platform": "Platform",
        "niche": "Niş / Kategori",
        "no_data": "Henüz veri bulunamadı. Colab veri motorunu çalıştırarak ilk analizleri gönderin.",
        "m_videos": "Analiz Edilen Viral",
        "m_outlier": "Ort. Viralite Çarpanı",
        "m_cuts": "Ort. Sahne Kesmesi",
        "m_duration": "Ort. Sahne Süresi",
        "tab_charts": "📊 Kurgu & Kanca Grafikleri",
        "tab_blueprints": "🎬 Saniye Saniye Montaj Reçeteleri",
        "tab_ai": "🤖 AI Kurgu & Senaryo Asistanı",
        "tab_audit": "🎥 Videomu Analiz Et",
        "chart1_title": "Kurgu Hızı vs. Viralite (Outlier Skoru)",
        "chart2_title": "En Çok Kazandıran Kanca (Hook) Türleri",
        "x_duration": "Ortalama Sahne Süresi (sn)",
        "y_outlier": "Viralite Çarpanı",
        "x_count": "Video Sayısı",
        "y_hook": "Kanca Türü",
        "first_3s": "İlk 3 Sn",
        "cuts": "Kesme",
        "views": "İzlenme",
        "style": "Kurgu Stili",
        "hook": "Kanca",
        "strategy": "Strateji",
        "ai_desc": "Kendi nişini veya fikrini yaz; veritabanındaki viral kurgu şablonlarına göre sana özel çekim/montaj planı üretsin.",
        "ai_placeholder": "Örn: Yapay zeka araçları tanıtan 25 saniyelik TikTok videosu için hızlı kurgu planı yaz",
        "ai_btn": "✨ Viral Kurgu Planı Oluştur",
        "ai_warn": "Lütfen önce bir fikir veya niş yazın.",
        "ai_spin": "Viral reçeteler analiz ediliyor...",
        "audit_desc": "Kendi dikey videonu (MP4/MOV) yükle; yapay zeka ilk 3 saniye kancanı, kesme hızını ve viralite potansiyelini puanlasın.",
        "audit_upload": "Videonu Seç (Maks. 50 MB)",
        "audit_btn": "🚀 Videomu Şimdi Analiz Et",
        "audit_spin": "Sahne kesmeleri ölçülüyor ve Gemini kurgu yönetmeni videonu izliyor...",
        "audit_dur": "Video Süresi",
        "audit_cuts": "Toplam Kesme",
        "audit_pace": "Ort. Sahne Süresi",
        "audit_3s": "İlk 3 Sn Kesmesi",
        "ai_prompt_lang": "Yanıtı tamamen Türkçe olarak yaz."
    },
    "English": {
        "dir": "ltr",
        "title": "⚡ TrendPulse AI — Viral Editing & Trend Engine",
        "subtitle": "Editing pacing, first 3-second hooks, and virality math for TikTok & Reels",
        "filters": "Filters",
        "platform": "Platform",
        "niche": "Niche / Category",
        "no_data": "No data found yet. Run your Colab worker to push the first analyses.",
        "m_videos": "Analyzed Virals",
        "m_outlier": "Avg. Outlier Score",
        "m_cuts": "Avg. Scene Cuts",
        "m_duration": "Avg. Scene Duration",
        "tab_charts": "📊 Pacing & Hook Analytics",
        "tab_blueprints": "🎬 Second-by-Second Blueprints",
        "tab_ai": "🤖 AI Editing & Script Assistant",
        "tab_audit": "🎥 Audit My Video",
        "chart1_title": "Editing Speed vs. Virality (Outlier Score)",
        "chart2_title": "Top Performing Hook Types",
        "x_duration": "Avg. Scene Duration (sec)",
        "y_outlier": "Outlier Score",
        "x_count": "Video Count",
        "y_hook": "Hook Type",
        "first_3s": "First 3s",
        "cuts": "Cuts",
        "views": "Views",
        "style": "Editing Style",
        "hook": "Hook",
        "strategy": "Strategy",
        "ai_desc": "Enter your niche or video idea; get a custom second-by-second editing blueprint based on proven viral patterns.",
        "ai_placeholder": "E.g., Write a fast-paced 25-second TikTok editing blueprint showcasing AI tools",
        "ai_btn": "✨ Generate Viral Blueprint",
        "ai_warn": "Please enter a video idea or niche first.",
        "ai_spin": "Analyzing viral blueprints...",
        "audit_desc": "Upload your vertical video (MP4/MOV); AI will score your first 3-second hook, pacing speed, and virality potential.",
        "audit_upload": "Choose Your Video (Max 50 MB)",
        "audit_btn": "🚀 Analyze My Video Now",
        "audit_spin": "Detecting scene cuts and analyzing hook retention...",
        "audit_dur": "Duration",
        "audit_cuts": "Total Cuts",
        "audit_pace": "Avg. Scene Length",
        "audit_3s": "First 3s Cuts",
        "ai_prompt_lang": "Write the entire response in English."
    },
    "العربية": {
        "dir": "rtl",
        "title": "⚡ TrendPulse AI — محرك المونتاج والترندات الفيروسية",
        "subtitle": "تحليل سرعة المونتاج، خطاف أول 3 ثوانٍ، ومعادلة الانتشار لتيك توك وريلز",
        "filters": "الفلاتر",
        "platform": "المنصة",
        "niche": "المجال / الفئة",
        "no_data": "لا توجد بيانات بعد. قم بتشغيل محرك Colab لإرسال التحليلات الأولى.",
        "m_videos": "الفيديوهات المحللة",
        "m_outlier": "متوسط مضاعف الانتشار",
        "m_cuts": "متوسط القطعات",
        "m_duration": "متوسط مدة المشهد",
        "tab_charts": "📊 رسوم المونتاج والخطافات",
        "tab_blueprints": "🎬 مخططات المونتاج ثانية بثانية",
        "tab_ai": "🤖 مساعد المونتاج والسيناريو الذكي",
        "tab_audit": "🎥 تحليل الفيديو الخاص بي",
        "chart1_title": "سرعة المونتاج مقابل الانتشار",
        "chart2_title": "أكثر أنواع الخطافات (Hook) نجاحاً",
        "x_duration": "متوسط مدة المشهد (ثانية)",
        "y_outlier": "مضاعف الانتشار",
        "x_count": "عدد الفيديوهات",
        "y_hook": "نوع الخطاف",
        "first_3s": "أول 3 ثوانٍ",
        "cuts": "قطعة",
        "views": "المشاهدات",
        "style": "أسلوب المونتاج",
        "hook": "الخطاف",
        "strategy": "الاستراتيجية",
        "ai_desc": "اكتب مجالك أو فكرتك؛ وسيقوم الذكاء الاصطناعي بإنشاء خطة مونتاج مخصصة بناءً على أنماط الفيديوهات الفيروسية.",
        "ai_placeholder": "مثال: اكتب خطة مونتاج سريعة لفيديو تيك توك مدته 25 ثانية عن أدوات الذكاء الاصطناعي",
        "ai_btn": "✨ إنشاء خطة مونتاج فيروسية",
        "ai_warn": "يرجى كتابة فكرة أو مجال أولاً.",
        "ai_spin": "جاري تحليل الأنماط الفيروسية...",
        "audit_desc": "ارفع الفيديو الخاص بك (MP4/MOV) ليقوم الذكاء الاصطناعي بتقييم خطاف أول 3 ثوانٍ وسرعة المونتاج.",
        "audit_upload": "اختر الفيديو (الحد الأقصى 50 ميجابايت)",
        "audit_btn": "🚀 تحليل الفيديو الآن",
        "audit_spin": "جاري قياس القطعات وتحليل الفيديو...",
        "audit_dur": "مدة الفيديو",
        "audit_cuts": "إجمالي القطعات",
        "audit_pace": "متوسط مدة المشهد",
        "audit_3s": "قطعات أول 3 ثوانٍ",
        "ai_prompt_lang": "اكتب الإجابة بالكامل باللغة العربية الفصحى."
    },
    "हिन्दी": {
        "dir": "ltr",
        "title": "⚡ TrendPulse AI — वायरल एडिटिंग और ट्रेंड इंजन",
        "subtitle": "TikTok और Reels के लिए एडिटिंग स्पीड, पहले 3 सेकंड का हुक और वायरल गणित",
        "filters": "फ़िल्टर",
        "platform": "प्लेटफ़ॉर्म",
        "niche": "श्रेणी / निश",
        "no_data": "अभी तक कोई डेटा नहीं मिला। पहला विश्लेषण भेजने के लिए Colab इंजन चलाएँ।",
        "m_videos": "विश्लेषित वायरल वीडियो",
        "m_outlier": "औसत वायरल स्कोर",
        "m_cuts": "औसत सीन कट्स",
        "m_duration": "औसत सीन अवधि",
        "tab_charts": "📊 एडिटिंग और हुक एनालिटिक्स",
        "tab_blueprints": "🎬 सेकंड-दर-सेकंड एडिटिंग ब्लूप्रिंट",
        "tab_ai": "🤖 AI एडिटिंग और स्क्रिप्ट असिस्टेंट",
        "tab_audit": "🎥 मेरा वीडियो एनालाइज़ करें",
        "chart1_title": "एडिटिंग स्पीड बनाम वायरलिटी",
        "chart2_title": "सबसे सफल हुक (Hook) प्रकार",
        "x_duration": "औसत सीन अवधि (सेकंड)",
        "y_outlier": "वायरल स्कोर",
        "x_count": "वीडियो की संख्या",
        "y_hook": "हुक प्रकार",
        "first_3s": "पहले 3 सेकंड",
        "cuts": "कट्स",
        "views": "व्यूज़",
        "style": "एडिटिंग स्टाइल",
        "hook": "हुक",
        "strategy": "रणनीति",
        "ai_desc": "अपना आइडिया या विषय लिखें; वायरल पैटर्न के आधार पर अपने वीडियो के लिए कस्टम एडिटिंग प्लान प्राप्त करें।",
        "ai_placeholder": "उदाहरण: AI टूल्स दिखाने वाले 25-सेकंड के वीडियो के लिए तेज़ एडिटिंग प्लान लिखें",
        "ai_btn": "✨ वायरल ब्लूप्रिंट बनाएं",
        "ai_warn": "कृपया पहले कोई आइडिया या विषय लिखें।",
        "ai_spin": "वायरल पैटर्न का विश्लेषण हो रहा है...",
        "audit_desc": "अपना वीडियो (MP4/MOV) अपलोड करें; AI आपके पहले 3 सेकंड के हुक और एडिटिंग स्पीड को स्कोर करेगा।",
        "audit_upload": "अपना वीडियो चुनें (अधिकतम 50 MB)",
        "audit_btn": "🚀 मेरा वीडियो अभी एनालाइज़ करें",
        "audit_spin": "सीन कट्स मापे जा रहे हैं और वीडियो का विश्लेषण हो रहा है...",
        "audit_dur": "अवधि",
        "audit_cuts": "कुल कट्स",
        "audit_pace": "औसत सीन लंबाई",
        "audit_3s": "पहले 3 सेकंड के कट्स",
        "ai_prompt_lang": "पूरा उत्तर स्पष्ट और सरल हिंदी में लिखें।"
    }
}

# 3. Yan Menü (Dil Seçici ve Kompakt Genişlik Ayarı)
with st.sidebar:
    selected_lang = st.selectbox("🌐 Dil / Language / اللغة / भाषा", list(TRANSLATIONS.keys()), index=0)
    t = TRANSLATIONS[selected_lang]

st.markdown(f"""
    <style>
        section[data-testid="stSidebar"] {{
            width: 250px !important;
        }}
        .block-container {{
            padding-top: 2rem !important;
            padding-left: 2rem !important;
            padding-right: 2rem !important;
            max-width: 100% !important;
            direction: {t['dir']};
        }}
    </style>
""", unsafe_allow_html=True)

st.title(t["title"])
st.caption(t["subtitle"])

# 4. Supabase Bağlantısı
SUPABASE_URL = st.secrets.get("SUPABASE_URL", os.environ.get("SUPABASE_URL", "")).strip().rstrip("/")
SUPABASE_KEY = st.secrets.get("SUPABASE_KEY", os.environ.get("SUPABASE_KEY", "")).strip()
GEMINI_API_KEY = st.secrets.get("GEMINI_API_KEY", os.environ.get("GEMINI_API_KEY", "")).strip()

@st.cache_data(ttl=60)
def load_data():
    if not SUPABASE_URL or not SUPABASE_KEY:
        return pd.DataFrame()
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
    response = supabase.table("trend_videos").select("*").order("created_at", desc=True).execute()
    return pd.DataFrame(response.data)

df = load_data()

if df.empty:
    st.warning(t["no_data"])
    st.stop()

# 5. Yan Menü Filtreleri
st.sidebar.header(t["filters"])
platforms = st.sidebar.multiselect(t["platform"], options=df["platform"].unique(), default=df["platform"].unique())
niches = st.sidebar.multiselect(t["niche"], options=df["niche"].unique(), default=df["niche"].unique())

filtered_df = df[(df["platform"].isin(platforms)) & (df["niche"].isin(niches))].copy()

# 6. Üst KPI Kartları
col1, col2, col3, col4 = st.columns(4)
col1.metric(t["m_videos"], len(filtered_df))
col2.metric(t["m_outlier"], f"{filtered_df['outlier_score'].mean():.1f}x")
col3.metric(t["m_cuts"], f"{filtered_df['total_cuts'].mean():.1f}")
col4.metric(t["m_duration"], f"{filtered_df['avg_scene_duration'].mean():.2f} sn")

st.divider()

# 7. Sekmeli Ferah Yapı (4 Sekme: Grafikler, Reçeteler, AI Asistan, Canlı Video Denetimi)
tab1, tab2, tab3, tab4 = st.tabs([t["tab_charts"], t["tab_blueprints"], t["tab_ai"], t["tab_audit"]])

with tab1:
    c1, c2 = st.columns([1, 1], gap="large")
    with c1:
        st.subheader(t["chart1_title"])
        fig_pace = px.scatter(
            filtered_df,
            x="avg_scene_duration",
            y="outlier_score",
            size="views",
            color="platform",
            hover_data=["video_title", "hook_type", "total_cuts"],
            labels={"avg_scene_duration": t["x_duration"], "outlier_score": t["y_outlier"]}
        )
        fig_pace.update_layout(margin=dict(l=10, r=10, t=20, b=10), height=380)
        st.plotly_chart(fig_pace, use_container_width=True)

    with c2:
        st.subheader(t["chart2_title"])
        filtered_df["short_hook"] = filtered_df["hook_type"].apply(
            lambda x: (x[:26] + "...") if isinstance(x, str) and len(x) > 26 else str(x)
        )
        hook_counts = filtered_df.groupby(["short_hook", "hook_type"]).size().reset_index(name="count")
        fig_hooks = px.bar(
            hook_counts,
            x="count",
            y="short_hook",
            orientation="h",
            hover_data={"short_hook": False, "hook_type": True, "count": True},
            labels={"count": t["x_count"], "short_hook": t["y_hook"]}
        )
        fig_hooks.update_layout(margin=dict(l=10, r=10, t=20, b=10), height=380)
        st.plotly_chart(fig_hooks, use_container_width=True)

with tab2:
    for _, row in filtered_df.iterrows():
        with st.expander(f"🎬 [{row['platform'].upper()}] {row['video_title']} — Outlier: {row['outlier_score']}x | {t['first_3s']}: {row['first_3s_cuts']} {t['cuts']}"):
            m1, m2, m3 = st.columns(3)
            m1.write(f"**{t['views']}:** {row['views']:,}")
            m2.write(f"**{t['style']}:** {row['editing_style']}")
            m3.write(f"**{t['hook']}:** {row['hook_type']}")
            st.info(f"**{t['strategy']}:** {row['summary_text']}")
            if isinstance(row["montage_blueprint"], list):
                for step in row["montage_blueprint"]:
                    st.markdown(f"- {step}")

with tab3:
    st.write(t["ai_desc"])
    user_idea = st.text_input(t["ai_placeholder"])

    if st.button(t["ai_btn"]):
        if not user_idea:
            st.warning(t["ai_warn"])
        elif not GEMINI_API_KEY:
            st.error("GEMINI_API_KEY eksik.")
        else:
            with st.spinner(t["ai_spin"]):
                top_patterns = "\n".join(
                    f"- Hook: {r['hook_type']} | Cuts: {r['total_cuts']} | Strategy: {r['summary_text']}"
                    for _, r in filtered_df.head(5).iterrows()
                )
                client = genai.Client(api_key=GEMINI_API_KEY)
                prompt = (
                    f"Use these proven viral editing patterns:\n{top_patterns}\n\n"
                    f"Create a second-by-second editing & hook script for this idea: '{user_idea}'. "
                    f"{t['ai_prompt_lang']}"
                )
                ai_resp = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt
                )
                st.markdown(ai_resp.text)

with tab4:
    st.write(t["audit_desc"])
    uploaded_vid = st.file_uploader(t["audit_upload"], type=["mp4", "mov"])
    
    if uploaded_vid is not None:
        if st.button(t["audit_btn"]):
            if not GEMINI_API_KEY:
                st.error("GEMINI_API_KEY eksik.")
            else:
                with st.spinner(t["audit_spin"]):
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmp:
                        tmp.write(uploaded_vid.read())
                        tmp_path = tmp.name
                    try:
                        # 1. PySceneDetect ile teknik kurgu hızını ölç
                        video = open_video(tmp_path)
                        scene_manager = SceneManager()
                        scene_manager.add_detector(ContentDetector(threshold=27.0))
                        scene_manager.detect_scenes(video)
                        scene_list = scene_manager.get_scene_list()

                        dur = video.duration.seconds
                        cuts = len(scene_list)
                        avg_dur = round(dur / max(cuts, 1), 2)
                        cuts_3s = sum(1 for s in scene_list if s[0].seconds <= 3.0)

                        a1, a2, a3, a4 = st.columns(4)
                        a1.metric(t["audit_dur"], f"{dur:.1f} sn")
                        a2.metric(t["audit_cuts"], cuts)
                        a3.metric(t["audit_pace"], f"{avg_dur} sn")
                        a4.metric(t["audit_3s"], cuts_3s)

                        # 2. Gemini 3.8 Flash ile videoyu izleyip kurgu eleştirisi yap
                        client = genai.Client(api_key=GEMINI_API_KEY)
                        g_file = client.files.upload(file=tmp_path)
                        while g_file.state.name == "PROCESSING":
                            time.sleep(1)
                            g_file = client.files.get(name=g_file.name)

                        avg_viral_pace = filtered_df["avg_scene_duration"].mean()
                        audit_prompt = (
                            f"Act as an elite viral short-form video editor. Audit this uploaded video. "
                            f"Technical metrics: Duration={dur:.1f}s, Total Cuts={cuts}, Avg Scene Duration={avg_dur}s, First 3s Cuts={cuts_3s}. "
                            f"Benchmark viral avg scene duration in database: {avg_viral_pace:.2f}s. "
                            f"Give: 1) Virality Score out of 100, 2) First 3-second hook critique, "
                            f"3) Exact timestamps where the user should add cuts, zooms, or B-roll to boost retention. "
                            f"{t['ai_prompt_lang']}"
                        )
                        audit_resp = client.models.generate_content(
                            model="gemini-3.8-flash",
                            contents=[g_file, audit_prompt]
                        )
                        client.files.delete(name=g_file.name)
                        st.markdown(audit_resp.text)
                    finally:
                        if os.path.exists(tmp_path):
                            os.remove(tmp_path)
