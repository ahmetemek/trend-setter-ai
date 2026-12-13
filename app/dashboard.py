import os
import sys
import time
import json
import html
import tempfile
import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import plotly.express as px
from supabase import create_client, Client
from google import genai

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.live_scanner import render_live_search_tab

# 1. Sayfa Yapılandırması
st.set_page_config(
    page_title="TrendPulse AI — Trend Setter & Studio",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 2. Çoklu Dil Sözlüğü (TR, EN, AR, HI)
TRANSLATIONS = {
    "Türkçe": {
        "dir": "ltr",
        "code": "tr",
        "title": "⚡ TrendPulse AI — Erken Trend Radarı & Çekim Stüdyosu",
        "subtitle": "Doyuma ulaşmamış mikro-trendleri yakala, formatı tek tıkla kendi nişine uyarla ve Teleprompter ile çek",
        "filters": "Radar Filtreleri",
        "platform": "Platform",
        "niche": "Niş / Kategori",
        "no_data": "Henüz veri bulunamadı. Otomatik veri motorunu çalıştırarak ilk analizleri gönderin.",
        "no_filter_data": "Seçili filtrelere uygun video bulunamadı. Sol menüden filtreleri genişletin.",
        "m_videos": "Radardaki Viral",
        "m_outlier": "Ort. Patlama Çarpanı",
        "m_cuts": "İdeal Sahne Kesmesi",
        "m_duration": "İdeal Sahne Süresi",
        "radar_banner_title": "🔥 BUGÜNÜN ERKEN TREND SİNYALİ",
        "radar_hook_win": "En Yüksek Çarpanlı Kanca",
        "radar_pace_win": "Kazanan Kurgu Hızı",
        "radar_first3_win": "İlk 3 Saniye Hedefi",
        "tab_radar": "🔥 Erken Trend Radarı",
        "tab_swipe": "🗂️ Format Kütüphanesi (Swipe File)",
        "tab_studio": "🎬 Çekim Stüdyosu & Teleprompter",
        "tab_audit": "⚔️ Rakip & Kurgu Teşhisi",
        "tab_live": "🔍 Canlı Trend Ara",
        "tab_about": "ℹ️ Nasıl Çalışır?",
        "breakout_header": "🚀 Doyuma Ulaşmadan Yakalanan Patlama Formatları",
        "breakout_sub": "Takipçi ortalamasının katbekat üzerine çıkan yüksek ivmeli videolar",
        "use_in_studio": "🎬 Stüdyoda Uyarla",
        "save_swipe": "⭐ Kaydet",
        "saved_swipe": "✅ Kaydedildi",
        "only_saved": "⭐ Sadece Kaydettiğim Formatları (Swipe File) Göster",
        "swipe_empty": "Henüz Swipe File klasörüne format kaydetmedin. Kartlardaki '⭐ Kaydet' butonunu kullan.",
        "studio_loaded": "🎯 Seçili Viral Format Stüdyoya Yüklendi:",
        "studio_clear": "Formatı Temizle (Sıfırdan Yaz)",
        "studio_topic_lbl": "Kendi Video Konunu / Ürününü / Nişini Yaz",
        "studio_topic_ph": "Örn: Yapay zeka ile günde 2 saatte içerik üreten freelancer iş modeli",
        "studio_duration_lbl": "Hedef Video Süresi",
        "studio_btn": "⚡ Viral Senaryo + Teleprompter Metni Üret",
        "studio_warn": "Lütfen önce videonun konusunu yaz.",
        "studio_spin": "Seçili viral formatın kurgu matematiği senin konuna uyarlanıyor...",
        "tp_title": "📺 Canlı Tarayıcı Teleprompter (Kameraya Bakarak Oku)",
        "tp_speed": "Akış Hızı",
        "tp_font": "Yazı Boyutu",
        "tp_mirror": "Ayna Modu (Cam Prompter)",
        "tp_play": "▶ Başlat",
        "tp_pause": "⏸ Duraklat",
        "tp_reset": "↺ Başa Sar",
        "tp_default_script": "Buraya üretilen senaryo otomatik gelecek veya kendi metnini doğrudan yapıştırıp kameraya bakarak okuyabilirsin.\n\nİlk 3 saniyede izleyiciyi durduracak sert bir kanca ile başla. Her 2 saniyede bir açı değiştir veya ekrana anahtar kelime yansıt!",
        "audit_mode_quick": "⚡ Hızlı Rakip & Kurgu Kıyaslama Teşhisi",
        "audit_mode_video": "🎥 Videomu Yükle (AI Görüntülü Teşhis)",
        "audit_dur": "Senin Video Süren (sn)",
        "audit_f3": "İlk 3 Saniyedeki Kesme Sayın",
        "audit_tot": "Toplam Sahne Kesme Sayın",
        "audit_hook_txt": "İlk 3 Saniye Kanca Cümlen (Opsiyonel)",
        "audit_run_quick": "⚔️ Rakiplerle Kıyasla ve Teşhis Koy",
        "audit_desc": "Kendi dikey videonu (MP4/MOV) yükle; yapay zeka ilk 3 saniye kancanı, kesme hızını ve nişindeki rakiplere göre eksiklerini puanlasın.",
        "audit_upload": "Videonu Seç (Maks. 50 MB)",
        "audit_btn": "🚀 Videomu Rakiplerle Kıyasla",
        "audit_spin": "Gemini kurgu yönetmeni videonu izliyor ve rakip verileriyle kıyaslıyor...",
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
        "busy_err": "AI sunucularında şu an anlık yoğunluk var, lütfen 5 saniye sonra tekrar tıklayın.",
        "ai_prompt_lang": "Yanıtı tamamen Türkçe olarak yaz.",
    },
    "English": {
        "dir": "ltr",
        "code": "en",
        "title": "⚡ TrendPulse AI — Early Trend Radar & Shooting Studio",
        "subtitle": "Catch unsaturated micro-trends early, adapt winning formats in one click, and shoot with a live Teleprompter",
        "filters": "Radar Filters",
        "platform": "Platform",
        "niche": "Niche / Category",
        "no_data": "No data found yet. Run your worker to push the first analyses.",
        "no_filter_data": "No videos match the current filters. Expand your sidebar selection.",
        "m_videos": "Virals on Radar",
        "m_outlier": "Avg. Breakout Multiplier",
        "m_cuts": "Target Scene Cuts",
        "m_duration": "Target Scene Pace",
        "radar_banner_title": "🔥 TODAY'S EARLY TREND SIGNAL",
        "radar_hook_win": "Highest Multiplier Hook",
        "radar_pace_win": "Winning Editing Pace",
        "radar_first3_win": "First 3s Cut Target",
        "tab_radar": "🔥 Early Trend Radar",
        "tab_swipe": "🗂️ Format Library (Swipe File)",
        "tab_studio": "🎬 Shooting Studio & Teleprompter",
        "tab_audit": "⚔️ Competitor & Pacing Audit",
        "tab_live": "🔍 Live Trend Search",
        "tab_about": "ℹ️ How It Works",
        "breakout_header": "🚀 Breakout Formats Caught Before Saturation",
        "breakout_sub": "High-velocity videos outperforming creator follower averages by multiples",
        "use_in_studio": "🎬 Adapt in Studio",
        "save_swipe": "⭐ Save",
        "saved_swipe": "✅ Saved",
        "only_saved": "⭐ Show Only My Saved Formats (Swipe File)",
        "swipe_empty": "Your Swipe File is empty. Click '⭐ Save' on any format card to build your collection.",
        "studio_loaded": "🎯 Viral Format Loaded into Studio:",
        "studio_clear": "Clear Format (Start Fresh)",
        "studio_topic_lbl": "Enter Your Video Topic / Product / Niche",
        "studio_topic_ph": "E.g., How freelancers use AI tools to produce client videos in 2 hours a day",
        "studio_duration_lbl": "Target Video Length",
        "studio_btn": "⚡ Generate Viral Script + Teleprompter",
        "studio_warn": "Please enter your video topic first.",
        "studio_spin": "Adapting the selected viral blueprint to your topic...",
        "tp_title": "📺 Live Browser Teleprompter (Read While Looking at Camera)",
        "tp_speed": "Scroll Speed",
        "tp_font": "Font Size",
        "tp_mirror": "Mirror Mode (Glass Rig)",
        "tp_play": "▶ Start",
        "tp_pause": "⏸ Pause",
        "tp_reset": "↺ Reset",
        "tp_default_script": "Your generated script will appear here automatically, or paste any script directly to read smoothly while recording.\n\nOpen with a pattern-interrupt hook in the first 3 seconds. Cut or punch-in every 2 seconds to lock retention!",
        "audit_mode_quick": "⚡ Instant Competitor & Pacing Diagnostic",
        "audit_mode_video": "🎥 Upload My Video (AI Vision Audit)",
        "audit_dur": "Your Video Duration (sec)",
        "audit_f3": "Your Cuts in First 3 Seconds",
        "audit_tot": "Your Total Scene Cuts",
        "audit_hook_txt": "Your First 3s Hook Line (Optional)",
        "audit_run_quick": "⚔️ Benchmark Against Niche Competitors",
        "audit_desc": "Upload your vertical video (MP4/MOV); AI will benchmark your first 3-second hook and pacing against top niche competitors.",
        "audit_upload": "Choose Your Video (Max 50 MB)",
        "audit_btn": "🚀 Benchmark My Video Now",
        "audit_spin": "Watching your video and benchmarking against niche competitors...",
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
        "busy_err": "AI servers are experiencing a temporary traffic spike. Please click again in 5 seconds.",
        "ai_prompt_lang": "Write the entire response in English.",
    },
    "العربية": {
        "dir": "rtl",
        "code": "ar",
        "title": "⚡ TrendPulse AI — رادار الترند المبكر واستوديو التصوير",
        "subtitle": "اكتشف الترندات الصاعدة قبل تشبعها، خصص القالب بنقرة واحدة، وصوّر باستخدام الملقن المباشر",
        "filters": "فلاتر الرادار",
        "platform": "المنصة",
        "niche": "المجال / الفئة",
        "no_data": "لا توجد بيانات بعد. قم بتشغيل محرك البيانات لإرسال التحليلات الأولى.",
        "no_filter_data": "لا توجد فيديوهات تطابق الفلاتر الحالية.",
        "m_videos": "فيديوهات الرادار",
        "m_outlier": "متوسط مضاعف الانتشار",
        "m_cuts": "القطعات المثالية",
        "m_duration": "مدة المشهد المثالية",
        "radar_banner_title": "🔥 إشارة الترند المبكر اليوم",
        "radar_hook_win": "أقوى نوع خطاف",
        "radar_pace_win": "سرعة المونتاج الفائزة",
        "radar_first3_win": "هدف أول 3 ثوانٍ",
        "tab_radar": "🔥 رادار الترند المبكر",
        "tab_swipe": "🗂️ مكتبة القوالب (Swipe File)",
        "tab_studio": "🎬 استوديو التصوير والملقن",
        "tab_audit": "⚔️ تشخيص المنافسين والمونتاج",
        "tab_live": "🔍 بحث الترند المباشر",
        "tab_about": "ℹ️ كيف يعمل؟",
        "breakout_header": "🚀 قوالب صاعدة تم رصدها قبل التشبع",
        "breakout_sub": "فيديوهات حققت أضعاف متوسط مشاهدات الحساب في وقت قياسي",
        "use_in_studio": "🎬 خصص في الاستوديو",
        "save_swipe": "⭐ حفظ",
        "saved_swipe": "✅ محفوظ",
        "only_saved": "⭐ عرض القوالب المحفوظة فقط (Swipe File)",
        "swipe_empty": "مجلد الحفظ فارغ. اضغط على '⭐ حفظ' في أي بطاقة لإضافتها هنا.",
        "studio_loaded": "🎯 تم تحميل القالب الفيروسي في الاستوديو:",
        "studio_clear": "مسح القالب (البدء من الصفر)",
        "studio_topic_lbl": "اكتب موضوع الفيديو أو منتجك",
        "studio_topic_ph": "مثال: كيف تستخدم أدوات الذكاء الاصطناعي لصناعة المحتوى في ساعتين يومياً",
        "studio_duration_lbl": "مدة الفيديو المستهدفة",
        "studio_btn": "⚡ إنشاء السيناريو + نص الملقن",
        "studio_warn": "يرجى كتابة موضوع الفيديو أولاً.",
        "studio_spin": "جاري تكييف القالب الفيروسي مع موضوعك...",
        "tp_title": "📺 الملقن النصي المباشر (اقرأ أثناء النظر للكاميرا)",
        "tp_speed": "سرعة التمرير",
        "tp_font": "حجم الخط",
        "tp_mirror": "وضع المرآة",
        "tp_play": "▶ ابدأ",
        "tp_pause": "⏸ إيقاف مؤقت",
        "tp_reset": "↺ إعادة",
        "tp_default_script": "سيظهر السيناريو هنا تلقائياً، أو الصق نصك مباشرة للقراءة بسلاسة أثناء التصوير.\n\nابدأ بخطاف قوي في أول 3 ثوانٍ، وغيّر زاوية المشهد كل ثانيتين!",
        "audit_mode_quick": "⚡ تشخيص سريع ومقارنة بالمنافسين",
        "audit_mode_video": "🎥 ارفع الفيديو (تحليل بصري بالذكاء الاصطناعي)",
        "audit_dur": "مدة الفيديو الخاص بك (ثانية)",
        "audit_f3": "عدد القطعات في أول 3 ثوانٍ",
        "audit_tot": "إجمالي قطعات المشاهد",
        "audit_hook_txt": "جملة الخطاف في أول 3 ثوانٍ (اختياري)",
        "audit_run_quick": "⚔️ قارن مع المنافسين وشخّص الأداء",
        "audit_desc": "ارفع الفيديو الخاص بك (MP4/MOV) ليقوم الذكاء الاصطناعي بمقارنة خطافك وسرعة مونتاجك مع المنافسين.",
        "audit_upload": "اختر الفيديو (الحد الأقصى 50 ميجابايت)",
        "audit_btn": "🚀 قارن الفيديو الآن",
        "audit_spin": "جاري مشاهدة الفيديو ومقارنته مع بيانات المنافسين...",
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
        "busy_err": "خوادم الذكاء الاصطناعي مزدحمة حالياً، يرجى المحاولة مرة أخرى بعد 5 ثوانٍ.",
        "ai_prompt_lang": "اكتب الإجابة بالكامل باللغة العربية الفصحى.",
    },
    "हिन्दी": {
        "dir": "ltr",
        "code": "hi",
        "title": "⚡ TrendPulse AI — अर्ली ट्रेंड रडार और शूटिंग स्टूडियो",
        "subtitle": "सैचुरेशन से पहले उभरते माइक्रो-ट्रेंड पकड़ें, एक क्लिक में स्क्रिप्ट बनाएं और टेलीप्रॉम्प्टर से शूट करें",
        "filters": "रडार फ़िल्टर",
        "platform": "प्लेटफ़ॉर्म",
        "niche": "श्रेणी / निश",
        "no_data": "अभी तक कोई डेटा नहीं मिला। पहला विश्लेषण भेजने के लिए डेटा इंजन चलाएँ।",
        "no_filter_data": "वर्तमान फ़िल्टर से कोई वीडियो मेल नहीं खाता।",
        "m_videos": "रडार पर वायरल",
        "m_outlier": "औसत ब्रेकआउट गुणांक",
        "m_cuts": "आदर्श सीन कट्स",
        "m_duration": "आदर्श सीन गति",
        "radar_banner_title": "🔥 आज का अर्ली ट्रेंड सिग्नल",
        "radar_hook_win": "सबसे सफल हुक प्रकार",
        "radar_pace_win": "विजेता एडिटिंग गति",
        "radar_first3_win": "पहले 3 सेकंड का लक्ष्य",
        "tab_radar": "🔥 अर्ली ट्रेंड रडार",
        "tab_swipe": "🗂️ फ़ॉर्मेट लाइब्रेरी (Swipe File)",
        "tab_studio": "🎬 शूटिंग स्टूडियो और टेलीप्रॉम्प्टर",
        "tab_audit": "⚔️ प्रतिद्वंद्वी और एडिटिंग जांच",
        "tab_live": "🔍 लाइव ट्रेंड खोजें",
        "tab_about": "ℹ️ यह कैसे काम करता है?",
        "breakout_header": "🚀 सैचुरेशन से पहले पकड़े गए ब्रेकआउट फ़ॉर्मेट",
        "breakout_sub": "छोटे अकाउंट्स पर कई गुना अधिक व्यूज़ लाने वाले तेज़ ट्रेंड",
        "use_in_studio": "🎬 स्टूडियो में बदलें",
        "save_swipe": "⭐ सेव करें",
        "saved_swipe": "✅ सेव हो गया",
        "only_saved": "⭐ केवल मेरे सेव किए गए फ़ॉर्मेट (Swipe File) दिखाएं",
        "swipe_empty": "आपकी Swipe File खाली है। किसी भी कार्ड पर '⭐ सेव करें' दबाएं।",
        "studio_loaded": "🎯 वायरल फ़ॉर्मेट स्टूडियो में लोड हो गया:",
        "studio_clear": "फ़ॉर्मेट हटाएं (नया लिखें)",
        "studio_topic_lbl": "अपना वीडियो विषय / प्रोडक्ट / निश लिखें",
        "studio_topic_ph": "उदाहरण: AI टूल्स से रोज़ 2 घंटे में क्लाइंट वीडियो कैसे बनाएं",
        "studio_duration_lbl": "लक्षित वीडियो अवधि",
        "studio_btn": "⚡ वायरल स्क्रिप्ट + टेलीप्रॉम्प्टर बनाएं",
        "studio_warn": "कृपया पहले अपना वीडियो विषय लिखें।",
        "studio_spin": "चुने गए वायरल फ़ॉर्मेट को आपके विषय के अनुसार ढाला जा रहा है...",
        "tp_title": "📺 लाइव ब्राउज़र टेलीप्रॉम्प्टर (कैमरे में देखकर पढ़ें)",
        "tp_speed": "स्क्रॉल गति",
        "tp_font": "फ़ॉन्ट आकार",
        "tp_mirror": "मिरर मोड",
        "tp_play": "▶ शुरू करें",
        "tp_pause": "⏸ रोकें",
        "tp_reset": "↺ रीसेट",
        "tp_default_script": "आपकी स्क्रिप्ट यहाँ अपने आप आ जाएगी, या रिकॉर्डिंग करते समय पढ़ने के लिए सीधे यहाँ पेस्ट करें।\n\nपहले 3 सेकंड में दमदार हुक से शुरुआत करें और हर 2 सेकंड में सीन बदलें!",
        "audit_mode_quick": "⚡ त्वरित प्रतिद्वंद्वी और एडिटिंग तुलना",
        "audit_mode_video": "🎥 मेरा वीडियो अपलोड करें (AI विज़न जांच)",
        "audit_dur": "आपके वीडियो की अवधि (सेकंड)",
        "audit_f3": "पहले 3 सेकंड में कट्स की संख्या",
        "audit_tot": "कुल सीन कट्स",
        "audit_hook_txt": "पहले 3 सेकंड की हुक लाइन (वैकल्पिक)",
        "audit_run_quick": "⚔️ प्रतिद्वंद्वियों से तुलना करें",
        "audit_desc": "अपना वीडियो (MP4/MOV) अपलोड करें; AI आपके हुक और एडिटिंग स्पीड की तुलना शीर्ष प्रतिद्वंद्वियों से करेगा।",
        "audit_upload": "अपना वीडियो चुनें (अधिकतम 50 MB)",
        "audit_btn": "🚀 अभी तुलना करें",
        "audit_spin": "वीडियो देखा जा रहा है और प्रतिद्वंद्वी डेटा से तुलना हो रही है...",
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
        "busy_err": "AI सर्वर पर अभी अधिक लोड है, कृपया 5 सेकंड बाद पुनः प्रयास करें।",
        "ai_prompt_lang": "पूरा उत्तर स्पष्ट और सरल हिंदी में लिखें।",
    },
}


def render_about_tab(lang_code: str = "tr"):
    content = {
        "tr": {
            "hero_title": "ℹ️ TrendPulse AI Nedir & Nasıl Çalışır?",
            "hero_sub": "TrendPulse AI; TikTok ve Instagram Reels üzerindeki viral kısa videoları yalnızca izlenme sayılarına göre listeleyen pasif bir analiz aracı değil, videoların kurgu matematiğini çözüp çekime hazır senaryoya dönüştüren uçtan uca bir içerik üretim stüdyosudur.",
            "pipeline_header": "⚙️ Sistem Mimarisi: 4 Adımda Viralite Mühendisliği",
            "steps": [
                [
                    "1. Otonom & Canlı Veri Toplama",
                    "Arka planda çalışan zamanlayıcı (GitHub Actions) ve Apify veri motorları her saat belirlenen nişlerden yüksek etkileşimli TikTok ve Reels videolarını toplar. Dilerseniz Canlı Trend Ara sekmesinden anlık hashtag veya rakip analizi de başlatabilirsiniz.",
                ],
                [
                    "2. Çok Modlu Yapay Zeka Analizi",
                    "Toplanan videoların kapak kareleri, açıklamaları, süreleri ve etkileşim oranları Gemini AI tarafından incelenir. İlk 3 saniyedeki kanca türü, sahne geçiş sıklığı ve kurgu ritmi çıkarılır.",
                ],
                [
                    "3. Aykırı Değer (Outlier) Matematiği",
                    "Bir videonun büyük bir hesaptan geldiği için mi yoksa formatı gerçekten güçlü olduğu için mi izlendiğini ayırt etmek amacıyla izlenme sayısı takipçi tabanına oranlanır (Outlier Çarpanı).",
                ],
                [
                    "4. Çekim Stüdyosu & Uygulama",
                    "Beğendiğiniz herhangi bir viral format tek tıkla Çekim Stüdyosuna aktarılır; kendi konunuza uyarlanmış senaryoya dönüşür ve tarayıcı içi teleprompter ile doğrudan kayda hazır hale gelir.",
                ],
            ],
            "modules_header": "🧭 Stüdyo Modülleri Rehberi",
            "modules": [
                [
                    "🔥 Erken Trend Radarı",
                    "Veritabanındaki en yüksek çarpanlı viral videoları listeler. Kategori ve platform filtreleriyle nişinizde yükselen kurgu kalıplarını keşfedebilir, beğendiklerinizi Swipe File'a kaydedebilir veya doğrudan stüdyoya gönderebilirsiniz.",
                ],
                [
                    "📁 Format Kütüphanesi (Swipe File)",
                    "İleride kullanmak üzere yıldızladığınız başarılı video formatlarının toplandığı kişisel ilham arşivinizi yönetmenizi sağlar.",
                ],
                [
                    "🎬 Çekim Stüdyosu & Teleprompter",
                    "Seçilen bir viral videonun saniye saniye kurgu reçetesini kendi nişinize uyarlar. Akış hızı ve yazı boyutu ayarlanabilen kayan ekranlı teleprompter ile çekim yapmanızı kolaylaştırır.",
                ],
                [
                    "⚔️ Rakip & Kurgu Teşhisi",
                    "Kendi video sürenizi ve planladığınız sahne kesme sayısını sektördeki viral ortalamalarla kıyaslar; videonuzun temposunun yavaş kalıp kalmadığını teşhis eder.",
                ],
                [
                    "🔍 Canlı Trend Ara",
                    "Tekli veya çoklu hashtag (#uzay #space #nasa) ya da rakip kullanıcı adı girerek Apify üzerinden anlık veri çekmenizi ve sonuçları kalıcı olarak veritabanına eklemenizi sağlar.",
                ],
            ],
            "metrics_header": "📊 Temel Metrikler Sözlüğü",
            "metrics": [
                [
                    "🔥 Outlier Skoru (Viral Çarpan)",
                    "Videonun izlenme sayısının hesabın takipçi sayısına oranıdır. 10x ve üzeri bir çarpan, videonun hesap büyüklüğünden bağımsız olarak kurgu ve kanca gücüyle keşfete düştüğünü gösterir.",
                ],
                [
                    "⚡ İlk 3 Saniye Kesmesi",
                    "İzleyicinin videoyu kaydırmadan durmasını sağlayan ilk 3 saniyedeki görsel sahne/açı değişimi sayısıdır. Yüksek tutunma için genellikle 2–3 kesme idealdir.",
                ],
                [
                    "⏱️ Ort. Sahne Süresi (Tempo)",
                    "Toplam video süresinin toplam sahne kesme sayısına bölünmesiyle bulunur. Süre ne kadar kısaysa videonun görsel temposu o kadar dinamiktir.",
                ],
                [
                    "🪝 Kanca Türü (Hook Type)",
                    "İzleyiciyi ilk saniyede yakalayan psikolojik tetikleyicidir (Örn: Merak ve Şok, Karşılaştırma, Hata Gösterimi, Sonuçtan Başlama).",
                ],
            ],
            "tips_header": "💡 Hızlı Kullanım İpuçları",
            "tips": [
                "**Çoklu Hashtag Araması:** Canlı Trend Ara sekmesinde etiketleri `#uzay #space #nasa` veya `uzay, space, nasa` şeklinde yan yana yazarak tek seferde tarayabilirsiniz.",
                "**Tek Tıkla Uyarlama:** Radar veya Canlı Arama sonuçlarındaki **Stüdyoda Uyarla** butonuna bastığınızda ilgili videonun kurgu matematiği otomatik olarak Çekim Stüdyosu sekmesine yüklenir.",
                "**Otomatik Veri Güncelleme:** Arka plan işçisi her saat yeni videoları analiz edip veritabanına ekler; güncel kayıtları görmek için sayfayı yenilemeniz yeterlidir.",
            ],
        },
        "en": {
            "hero_title": "ℹ️ What is TrendPulse AI & How It Works",
            "hero_sub": "TrendPulse AI is an end-to-end short-form video production studio that reverse-engineers viral TikTok and Instagram Reels editing math into ready-to-shoot scripts.",
            "pipeline_header": "⚙️ System Architecture: 4-Step Virality Engine",
            "steps": [
                [
                    "1. Autonomous & Live Data Harvesting",
                    "An automated background worker and Apify scrapers collect high-performing TikTok and Reels videos hourly, plus on-demand scans anytime.",
                ],
                [
                    "2. Multimodal AI Blueprint Extraction",
                    "Gemini AI analyzes cover frames, captions, pacing, and engagement metrics to extract the first-3-second hook type and montage structure.",
                ],
                [
                    "3. Outlier Multiplier Math",
                    "Views are benchmarked against creator follower counts to separate true format-driven virality from large-account reach.",
                ],
                [
                    "4. Studio Adaptation & Teleprompter",
                    "Any viral blueprint can be sent to the Shooting Studio in one click, adapted to your topic, and recorded using the built-in browser teleprompter.",
                ],
            ],
            "modules_header": "🧭 Studio Modules Guide",
            "modules": [
                [
                    "🔥 Early Trend Radar",
                    "Discover top-performing viral formats filtered by platform and niche.",
                ],
                [
                    "📁 Format Library (Swipe File)",
                    "Save and organize your favorite winning video blueprints for future shoots.",
                ],
                [
                    "🎬 Shooting Studio & Teleprompter",
                    "Rewrite viral structures for your own niche and record with adjustable teleprompter scrolling.",
                ],
                [
                    "⚔️ Competitor & Editing Audit",
                    "Benchmark your planned video duration and cut count against viral niche averages.",
                ],
                [
                    "🔍 Live Trend Search",
                    "Run real-time multi-hashtag or competitor handle scans and save new insights directly to the database.",
                ],
            ],
            "metrics_header": "📊 Key Metrics Glossary",
            "metrics": [
                [
                    "🔥 Outlier Score",
                    "Ratio of video views to account followers. Scores above 10x indicate strong format-driven reach.",
                ],
                [
                    "⚡ First 3s Cuts",
                    "Number of visual scene changes in the opening 3 seconds to stop viewer scroll.",
                ],
                [
                    "⏱️ Avg. Scene Duration",
                    "Total duration divided by total cuts—measures overall editing speed and pacing.",
                ],
                [
                    "🪝 Hook Type",
                    "The psychological trigger used in the opening seconds (e.g., Curiosity & Shock, Bold Claim, Visual Contrast).",
                ],
            ],
            "tips_header": "💡 Quick Usage Tips",
            "tips": [
                "**Multi-Hashtag Scans:** Enter multiple tags like `#space #nasa #science` together in Live Trend Search.",
                "**One-Click Adaptation:** Click **Adapt in Studio** on any card to load its pacing blueprint into the teleprompter.",
                "**Continuous Updates:** New viral entries are ingested automatically every hour.",
            ],
        },
        "ar": {
            "hero_title": "ℹ️ ما هو TrendPulse AI وكيف يعمل؟",
            "hero_sub": "TrendPulse AI هو استوديو متكامل لإنتاج الفيديوهات القصيرة يقوم بتحليل رياضيات المونتاج للفيديوهات الفيروسية وتحويلها إلى نصوص جاهزة للتصوير.",
            "pipeline_header": "⚙️ آلية العمل في 4 خطوات",
            "steps": [
                [
                    "1. جمع البيانات التلقائي والمباشر",
                    "يقوم النظام بسحب أحدث الفيديوهات الرائجة كل ساعة عبر Apify، مع إمكانية البحث الفوري بالهاشتاغ أو اسم المنافس.",
                ],
                [
                    "2. تحليل الذكاء الاصطناعي للمونتاج",
                    "يحلل Gemini AI الصور المصغرة والنصوص والإيقاع لاستخراج خطاف الثواني الثلاث الأولى ومخطط المونتاج.",
                ],
                [
                    "3. معادلة المضاعف (Outlier Score)",
                    "مقارنة المشاهدات بعدد المتابعين لاكتشاف الفيديوهات التي نجحت بفضل قوة الفكرة والمونتاج.",
                ],
                [
                    "4. استوديو التصوير والتلقين",
                    "تحويل أي قالب ناجح إلى سيناريو مخصص لمجالك مع شاشة تلقين (Teleprompter) مدمجة.",
                ],
            ],
            "modules_header": "🧭 دليل أقسام المنصة",
            "modules": [
                [
                    "🔥 رادار الترند المبكر",
                    "استكشاف أقوى الفيديوهات الفيروسية حسب المنصة والمجال.",
                ],
                [
                    "📁 مكتبة القوالب (Swipe File)",
                    "حفظ القوالب المفضلة للرجوع إليها أثناء التصوير.",
                ],
                [
                    "🎬 استوديو التصوير والتلقين",
                    "تخصيص السيناريو والتلقين باستخدام شاشة التلقين الذكية.",
                ],
                [
                    "⚔️ فحص المنافسين والمونتاج",
                    "مقارنة سرعة مونتاج فيديوهاتك بمتوسط الفيديوهات الناجحة.",
                ],
                [
                    "🔍 البحث المباشر",
                    "فحص هاشتاغات متعددة أو حسابات منافسين بشكل فوري.",
                ],
            ],
            "metrics_header": "📊 قاموس المؤشرات الأساسية",
            "metrics": [
                [
                    "🔥 مضاعف الانتشار (Outlier)",
                    "نسبة المشاهدات إلى عدد المتابعين؛ كلما ارتفعت دلّت على قوة الفورمات.",
                ],
                [
                    "⚡ قطوع أول 3 ثوانٍ",
                    "عدد تغييرات المشهد في أول 3 ثوانٍ لجذب انتباه المشاهد.",
                ],
                [
                    "⏱️ متوسط مدة المشهد",
                    "إجمالي مدة الفيديو مقسوماً على عدد القطوع لقياس سرعة الإيقاع.",
                ],
                [
                    "🪝 نوع الخطاف (Hook)",
                    "الأسلوب النفسي المستخدم في بداية الفيديو لمنع التمرير.",
                ],
            ],
            "tips_header": "💡 نصائح سريعة",
            "tips": [
                "**البحث المتعدد:** يمكنك إدخال عدة هاشتاغات معاً في البحث المباشر.",
                "**التخصيص الفوري:** استخدم زر التخصيص لنقل أي قالب مباشرة إلى الاستوديو.",
            ],
        },
        "hi": {
            "hero_title": "ℹ️ TrendPulse AI क्या है और यह कैसे काम करता है?",
            "hero_sub": "TrendPulse AI एक एंड-टू-एंड शॉर्ट-फॉर्म वीडियो प्रोडक्शन स्टूडियो है जो वायरल TikTok और Instagram Reels की एडिटिंग गणित को समझकर उन्हें शूट करने के लिए तैयार स्क्रिप्ट में बदलता है।",
            "pipeline_header": "⚙️ सिस्टम आर्किटेक्चर: 4-स्टेप वायरल इंजन",
            "steps": [
                [
                    "1. ऑटोमेटिक और लाइव डेटा कलेक्शन",
                    "बैकग्राउंड वर्कर और Apify हर घंटे ट्रेंडिंग वीडियो इकट्ठा करते हैं, और आप लाइव स्कैनर से तुरंत सर्च भी कर सकते हैं।",
                ],
                [
                    "2. मल्टीमॉडल AI एडिटिंग विश्लेषण",
                    "Gemini AI थंबनेल, कैप्शन और पेसिंग का विश्लेषण करके पहले 3 सेकंड का हुक और सेकंड-दर-सेकंड एडिटिंग ब्लूप्रिंट निकालता है।",
                ],
                [
                    "3. आउटलायर मल्टीप्लायर गणित",
                    "व्यूज़ की तुलना फॉलोअर्स से करके असली फॉर्मेट-आधारित वायरल वीडियो की पहचान की जाती है।",
                ],
                [
                    "4. शूटिंग स्टूडियो और टेलीप्रॉम्प्टर",
                    "किसी भी वायरल फॉर्मेट को एक क्लिक में अपने विषय के अनुसार बदलें और इन-बिल्ट टेलीप्रॉम्प्टर से रिकॉर्ड करें।",
                ],
            ],
            "modules_header": "🧭 स्टूडियो मॉड्यूल गाइड",
            "modules": [
                [
                    "🔥 अर्ली ट्रेंड रडार",
                    "प्लेटफ़ॉर्म और निश के अनुसार शीर्ष वायरल फॉर्मेट खोजें।",
                ],
                [
                    "📁 फॉर्मेट लाइब्रेरी (Swipe File)",
                    "भविष्य की शूटिंग के लिए अपने पसंदीदा ब्लूप्रिंट सेव करें।",
                ],
                [
                    "🎬 शूटिंग स्टूडियो और टेलीप्रॉम्प्टर",
                    "वायरल स्क्रिप्ट को अपने विषय में बदलें और एडजस्टेबल स्पीड टेलीप्रॉम्प्टर से शूट करें।",
                ],
                [
                    "⚔️ प्रतिद्वंद्वी और एडिटिंग ऑडिट",
                    "अपने वीडियो की अवधि और कट्स की तुलना वायरल औसत से करें।",
                ],
                [
                    "🔍 लाइव ट्रेंड सर्च",
                    "एक साथ कई हैशटैग या प्रतिद्वंद्वी अकाउंट स्कैन करें।",
                ],
            ],
            "metrics_header": "📊 मुख्य मेट्रिक्स शब्दकोश",
            "metrics": [
                [
                    "🔥 आउटलायर स्कोर",
                    "वीडियो व्यूज़ और फॉलोअर्स का अनुपात। 10x+ स्कोर मजबूत वायरल फॉर्मेट दर्शाता है।",
                ],
                [
                    "⚡ पहले 3 सेकंड के कट्स",
                    "दर्शकों को रोकने के लिए शुरुआती 3 सेकंड में दृश्य बदलावों की संख्या।",
                ],
                [
                    "⏱️ औसत सीन अवधि",
                    "कुल अवधि को कुल कट्स से विभाजित करने पर प्राप्त एडिटिंग गति।",
                ],
                [
                    "🪝 हुक प्रकार",
                    "शुरुआती सेकंड में इस्तेमाल किया गया मनोवैज्ञानिक ट्रिगर।",
                ],
            ],
            "tips_header": "💡 त्वरित उपयोग सुझाव",
            "tips": [
                "**मल्टी-हैशटैग सर्च:** लाइव सर्च में `#space #nasa` जैसे कई टैग एक साथ दर्ज करें।",
                "**वन-क्लिक एडैप्टेशन:** किसी भी कार्ड पर स्टूडियो बटन दबाकर ब्लूप्रिंट को सीधे टेलीप्रॉम्प्टर में भेजें।",
            ],
        },
    }

    t_about = content.get(lang_code, content["en"])

    st.subheader(t_about["hero_title"])
    st.info(t_about["hero_sub"])

    st.markdown(f"### {t_about['pipeline_header']}")
    cols = st.columns(2)
    for idx, step_pair in enumerate(t_about["steps"]):
        with cols[idx % 2]:
            with st.container(border=True):
                st.markdown(f"**{step_pair[0]}**")
                st.caption(step_pair[1])

    st.markdown(f"### {t_about['modules_header']}")
    for mod_pair in t_about["modules"]:
        with st.container(border=True):
            st.markdown(f"**{mod_pair[0]}**")
            st.write(mod_pair[1])

    st.markdown(f"### {t_about['metrics_header']}")
    m_cols = st.columns(2)
    for idx, metric_pair in enumerate(t_about["metrics"]):
        with m_cols[idx % 2]:
            with st.container(border=True):
                st.markdown(f"**{metric_pair[0]}**")
                st.caption(metric_pair[1])

    st.markdown(f"### {t_about['tips_header']}")
    for tip in t_about["tips"]:
        st.markdown(f"- {tip}")


def translate_hook_type(raw_hook: str, lang_code: str = "tr") -> str:
    h = str(raw_hook or "").lower()

    if any(k in h for k in ["şok", "ters köşe", "absürt", "tezat", "shock", "twist"]):
        key = "shock"
    elif any(k in h for k in ["merak", "gizem", "sır", "curiosity", "mystery"]):
        key = "curiosity"
    elif any(k in h for k in ["gelir", "finans", "kanıt", "vaad", "tasarruf", "fırsat", "para", "income", "proof"]):
        key = "proof"
    elif any(k in h for k in ["duygusal", "yüzleşme", "başarı", "ilham", "umut", "hikaye", "emotion", "story"]):
        key = "emotion"
    elif any(k in h for k in ["sert", "meydan", "kışkırtıcı", "emir", "çatışma", "hata", "challenge", "truth"]):
        key = "challenge"
    elif any(k in h for k in ["kıyas", "sıralama", "liste", "karşılaştır", "compar", "list"]):
        key = "comparison"
    elif any(k in h for k in ["mizah", "şaka", "komik", "skeç", "humor", "funny"]):
        key = "humor"
    else:
        key = "general"

    translations = {
        "shock": {"tr": "Şok & Ters Köşe", "en": "Shock & Plot Twist", "ar": "صدمة ومفاجأة", "hi": "शॉक और ट्विस्ट"},
        "curiosity": {"tr": "Merak & Gizem", "en": "Curiosity & Mystery", "ar": "الفضول والغموض", "hi": "जिज्ञासा और रहस्य"},
        "proof": {"tr": "Gelir & Somut Kanıt", "en": "Income & Proof", "ar": "إثبات الدخل والنتائج", "hi": "आय और ठोस प्रमाण"},
        "emotion": {"tr": "Duygusal & İlham", "en": "Emotional & Story", "ar": "عاطفي وإلهام", "hi": "भावनात्मक कहानी"},
        "challenge": {"tr": "Sert Gerçek & Meydan Okuma", "en": "Harsh Truth & Challenge", "ar": "حقيقة صادمة وتحدي", "hi": "कड़वा सच और चुनौती"},
        "comparison": {"tr": "Kıyaslama & Liste", "en": "Comparison & List", "ar": "مقارنة وقائمة", "hi": "तुलना और सूची"},
        "humor": {"tr": "Mizah & Skeç", "en": "Humor & Skit", "ar": "فكاهة وتمثيل", "hi": "हास्य और स्किट"},
        "general": {"tr": "Doğrudan Değer & İpucu", "en": "Direct Value & Tip", "ar": "قيمة مباشرة ونصيحة", "hi": "सीधा मूल्य और टिप"},
    }
    return translations[key].get(lang_code, translations[key]["en"])


def render_teleprompter_widget(script_text: str, t: dict):
    """Tarayıcı içinde sıfır gecikmeyle çalışan etkileşimli Teleprompter bileşeni"""
    safe_text = html.escape(script_text).replace("\n", "<br>")
    direction = t["dir"]
    tp_html = f"""
    <div style="background:#0B0F19;border:1px solid #1E293B;border-radius:14px;padding:16px;font-family:system-ui,-apple-system,sans-serif;color:#F8FAFC;direction:{direction};">
        <div style="display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;margin-bottom:12px;padding-bottom:10px;border-bottom:1px solid #1E293B;">
            <div style="display:flex;gap:8px;align-items:center;">
                <button id="tpPlayBtn" onclick="togglePlay()" style="background:#00F2FE;color:#050811;border:none;padding:8px 16px;border-radius:8px;font-weight:700;cursor:pointer;">{t['tp_play']}</button>
                <button onclick="resetScroll()" style="background:#1E293B;color:#E2E8F0;border:1px solid #334155;padding:8px 12px;border-radius:8px;font-weight:600;cursor:pointer;">{t['tp_reset']}</button>
                <label style="font-size:13px;color:#94A3B8;display:flex;align-items:center;gap:4px;cursor:pointer;margin-left:8px;">
                    <input type="checkbox" id="tpMirror" onchange="toggleMirror()"> {t['tp_mirror']}
                </label>
            </div>
            <div style="display:flex;gap:14px;align-items:center;font-size:13px;color:#CBD5E1;">
                <label>{t['tp_speed']}: <input type="range" id="tpSpeed" min="1" max="10" value="3" style="vertical-align:middle;"></label>
                <label>{t['tp_font']}: <input type="range" id="tpFont" min="20" max="46" value="30" oninput="updateFont(this.value)" style="vertical-align:middle;"></label>
            </div>
        </div>
        <div style="position:relative;">
            <div style="position:absolute;top:38%;left:0;right:0;height:44px;border-top:2px solid rgba(0,242,254,0.45);border-bottom:2px solid rgba(0,242,254,0.45);background:rgba(0,242,254,0.06);pointer-events:none;z-index:2;"></div>
            <div id="tpViewport" style="height:290px;overflow-y:auto;padding:95px 24px 160px 24px;scroll-behavior:auto;line-height:1.55;font-size:30px;font-weight:600;text-align:center;">
                <div id="tpContent">{safe_text}</div>
            </div>
        </div>
    </div>
    <script>
        let playing = false;
        let timer = null;
        const playLabel = {json.dumps(t['tp_play'])};
        const pauseLabel = {json.dumps(t['tp_pause'])};

        function togglePlay() {{
            playing = !playing;
            const btn = document.getElementById('tpPlayBtn');
            btn.innerText = playing ? pauseLabel : playLabel;
            btn.style.background = playing ? '#FF2A85' : '#00F2FE';
            btn.style.color = playing ? '#FFFFFF' : '#050811';
            if (playing) {{
                timer = setInterval(() => {{
                    const vp = document.getElementById('tpViewport');
                    const spd = parseInt(document.getElementById('tpSpeed').value, 10);
                    vp.scrollTop += spd * 0.65;
                }}, 25);
            }} else {{
                clearInterval(timer);
            }}
        }}

        function resetScroll() {{
            if (playing) togglePlay();
            document.getElementById('tpViewport').scrollTop = 0;
        }}

        function updateFont(val) {{
            document.getElementById('tpViewport').style.fontSize = val + 'px';
        }}

        function toggleMirror() {{
            const checked = document.getElementById('tpMirror').checked;
            document.getElementById('tpContent').style.transform = checked ? 'scaleX(-1)' : 'none';
        }}
    </script>
    """
    components.html(tp_html, height=390)


# Session State Başlatma
if "swipe_file" not in st.session_state:
    st.session_state["swipe_file"] = {}
if "studio_template" not in st.session_state:
    st.session_state["studio_template"] = None
if "generated_tp_script" not in st.session_state:
    st.session_state["generated_tp_script"] = ""

# 3. Yan Menü & Özel Stüdyo CSS
with st.sidebar:
    selected_lang = st.selectbox("🌐 Dil / Language / اللغة / भाषा", list(TRANSLATIONS.keys()), index=0)
    t = TRANSLATIONS[selected_lang]

st.markdown(f"""
    <style>
        section[data-testid="stSidebar"] {{
            width: 260px !important;
        }}
        .block-container {{
            padding-top: 1.6rem !important;
            padding-left: 2rem !important;
            padding-right: 2rem !important;
            max-width: 100% !important;
            direction: {t['dir']};
        }}
        .radar-banner {{
            background: linear-gradient(135deg, rgba(0,242,254,0.12) 0%, rgba(255,42,133,0.12) 100%);
            border: 1px solid rgba(0,242,254,0.35);
            border-radius: 14px;
            padding: 16px 20px;
            margin-bottom: 18px;
        }}
        .format-card {{
            background: rgba(15, 23, 42, 0.72);
            border: 1px solid rgba(148, 163, 184, 0.22);
            border-radius: 14px;
            padding: 16px;
            margin-bottom: 10px;
        }}
        .badge-tt {{
            background: rgba(0, 242, 254, 0.16);
            color: #00F2FE;
            padding: 3px 9px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 700;
        }}
        .badge-ig {{
            background: rgba(255, 42, 133, 0.18);
            color: #FF2A85;
            padding: 3px 9px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 700;
        }}
        .badge-outlier {{
            background: rgba(250, 204, 21, 0.16);
            color: #FACC15;
            padding: 3px 9px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 700;
        }}
    </style>
""", unsafe_allow_html=True)

st.title(t["title"])
st.caption(t["subtitle"])

# 4. Supabase & Gemini Bağlantısı
SUPABASE_URL = st.secrets.get("SUPABASE_URL", os.environ.get("SUPABASE_URL", "")).strip().rstrip("/")
SUPABASE_KEY = st.secrets.get("SUPABASE_KEY", os.environ.get("SUPABASE_KEY", "")).strip()
GEMINI_API_KEY = st.secrets.get("GEMINI_API_KEY", os.environ.get("GEMINI_API_KEY", "")).strip()

supabase: Client | None = create_client(SUPABASE_URL, SUPABASE_KEY) if (SUPABASE_URL and SUPABASE_KEY) else None


def generate_safe_ai(client, contents):
    """503/429 yoğunluk veya 404 model hatasında otomatik yedek modele geçen dayanıklı AI çağrısı"""
    models_to_try = ["gemini-3.8-flash", "gemini-3.6-flash", "gemini-3.5-flash-lite", "gemini-2.5-flash"]
    last_err = None
    for m in models_to_try:
        for _ in range(2):
            try:
                return client.models.generate_content(model=m, contents=contents)
            except Exception as e:
                last_err = e
                if "404" in str(e):
                    break
                time.sleep(2)
    raise last_err


@st.cache_data(ttl=60)
def load_data():
    if supabase is None:
        return pd.DataFrame()
    response = supabase.table("trend_videos").select("*").order("created_at", desc=True).execute()
    return pd.DataFrame(response.data)


df = load_data()

if df.empty:
    st.warning(t["no_data"])
    st.stop()

df = df.drop_duplicates(subset=["platform", "video_title"], keep="first")

# 5. Yan Menü Filtreleri
st.sidebar.header(t["filters"])
platforms = st.sidebar.multiselect(t["platform"], options=df["platform"].unique(), default=df["platform"].unique())
niches = st.sidebar.multiselect(t["niche"], options=df["niche"].unique(), default=df["niche"].unique())

filtered_df = df[(df["platform"].isin(platforms)) & (df["niche"].isin(niches))].copy()

if filtered_df.empty:
    st.warning(t["no_filter_data"])
    st.stop()

filtered_df["localized_hook"] = filtered_df["hook_type"].apply(lambda x: translate_hook_type(x, t["code"]))
filtered_df["platform_label"] = filtered_df["platform"].astype(str).str.capitalize()

# Erken Trend Sinyali Hesaplamaları
hook_perf = filtered_df.groupby("localized_hook")["outlier_score"].mean().sort_values(ascending=False)
winning_hook = hook_perf.index[0] if not hook_perf.empty else "-"
top_quartile_df = filtered_df.nlargest(max(3, len(filtered_df) // 3), "outlier_score")
winning_pace = top_quartile_df["avg_scene_duration"].mean()
winning_first3 = top_quartile_df["first_3s_cuts"].mean()

# 6. Erken Trend Sinyal Şeridi & KPI Kartları
st.markdown(f"""
    <div class="radar-banner">
        <div style="font-weight:800;font-size:14px;letter-spacing:0.4px;color:#00F2FE;margin-bottom:8px;">
            {t['radar_banner_title']}
        </div>
        <div style="display:flex;flex-wrap:wrap;gap:24px;font-size:15px;">
            <div>🎯 <b>{t['radar_hook_win']}:</b> <span style="color:#FACC15;font-weight:700;">{winning_hook}</span></div>
            <div>⚡ <b>{t['radar_pace_win']}:</b> <span style="color:#00F2FE;font-weight:700;">{winning_pace:.2f} sn / sahne</span></div>
            <div>✂️ <b>{t['radar_first3_win']}:</b> <span style="color:#FF2A85;font-weight:700;">{winning_first3:.1f} {t['cuts']}</span></div>
        </div>
    </div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
col1.metric(t["m_videos"], len(filtered_df))
col2.metric(t["m_outlier"], f"{filtered_df['outlier_score'].mean():.1f}x")
col3.metric(t["m_cuts"], f"{top_quartile_df['total_cuts'].mean():.1f}")
col4.metric(t["m_duration"], f"{winning_pace:.2f} sn")

st.divider()

# 7. Sekmeli Yapı (Trend-Setter & Üretim Odaklı 6 Sekme)
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    t["tab_radar"],
    t["tab_swipe"],
    t["tab_studio"],
    t["tab_audit"],
    t["tab_live"],
    t["tab_about"],
])

# --- SEKME 1: ERKEN TREND RADARI ---
with tab1:
    st.subheader(t["breakout_header"])
    st.caption(t["breakout_sub"])

    breakout_df = filtered_df.sort_values(by="outlier_score", ascending=False).head(6).reset_index(drop=True)
    b_cols = st.columns(3)
    for idx, row in breakout_df.iterrows():
        vid_key = str(row.get("id", f"brk_{idx}_{row['video_title'][:20]}"))
        is_tt = str(row["platform"]).lower() == "tiktok"
        badge_cls = "badge-tt" if is_tt else "badge-ig"
        with b_cols[idx % 3]:
            st.markdown(f"""
                <div class="format-card">
                    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
                        <span class="{badge_cls}">{str(row['platform']).upper()} • {row['niche']}</span>
                        <span class="badge-outlier">🔥 {row['outlier_score']}x</span>
                    </div>
                    <div style="font-weight:700;font-size:15px;margin-bottom:8px;min-height:42px;">
                        {html.escape(str(row['video_title'])[:78])}...
                    </div>
                    <div style="font-size:13px;color:#94A3B8;margin-bottom:6px;">
                        🪝 <b>{row['localized_hook']}</b> &nbsp;|&nbsp; ⚡ {t['first_3s']}: <b>{row['first_3s_cuts']}</b> &nbsp;|&nbsp; ⏱️ <b>{row['avg_scene_duration']}s</b>
                    </div>
                    <div style="font-size:12px;color:#CBD5E1;background:rgba(30,41,59,0.65);padding:8px;border-radius:8px;">
                        {html.escape(str(row['summary_text'])[:135])}...
                    </div>
                </div>
            """, unsafe_allow_html=True)

            act1, act2 = st.columns([3, 2])
            if act1.button(t["use_in_studio"], key=f"radar_adapt_{vid_key}", use_container_width=True):
                st.session_state["studio_template"] = row.to_dict()
                st.toast(f"{t['studio_loaded']} {row['video_title'][:35]}...", icon="🎬")
            saved_flag = vid_key in st.session_state["swipe_file"]
            if act2.button(t["saved_swipe"] if saved_flag else t["save_swipe"], key=f"radar_save_{vid_key}", use_container_width=True):
                if saved_flag:
                    del st.session_state["swipe_file"][vid_key]
                else:
                    st.session_state["swipe_file"][vid_key] = row.to_dict()
                st.rerun()

    st.divider()
    c1, c2 = st.columns([1, 1], gap="large")
    with c1:
        st.subheader(t["chart1_title"])
        fig_pace = px.scatter(
            filtered_df,
            x="avg_scene_duration",
            y="outlier_score",
            size="views",
            color="platform_label",
            hover_name="video_title",
            hover_data={
                "localized_hook": True,
                "total_cuts": True,
                "views": ":,",
                "outlier_score": ":.1f",
                "avg_scene_duration": ":.2f",
                "platform_label": False,
            },
            log_y=True,
            size_max=34,
            color_discrete_map={"Tiktok": "#00F2FE", "Instagram": "#FF2A85"},
            labels={
                "avg_scene_duration": t["x_duration"],
                "outlier_score": t["y_outlier"],
                "platform_label": t["platform"],
                "localized_hook": t["y_hook"],
                "total_cuts": t["cuts"],
                "views": t["views"],
            },
        )
        fig_pace.update_traces(marker=dict(sizemin=9, opacity=0.88, line=dict(width=1.2, color="rgba(255,255,255,0.65)")))
        fig_pace.update_layout(
            margin=dict(l=10, r=10, t=20, b=10),
            height=380,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, title=""),
            xaxis=dict(gridcolor="rgba(255,255,255,0.08)", zeroline=False),
            yaxis=dict(gridcolor="rgba(255,255,255,0.08)", zeroline=False),
        )
        st.plotly_chart(fig_pace, use_container_width=True)

    with c2:
        st.subheader(t["chart2_title"])
        hook_counts = filtered_df["localized_hook"].value_counts().head(8).reset_index()
        hook_counts.columns = ["hook", "count"]
        hook_counts = hook_counts.sort_values("count", ascending=True)

        fig_hooks = px.bar(
            hook_counts,
            x="count",
            y="hook",
            orientation="h",
            text="count",
            color="count",
            color_continuous_scale=["#3B82F6", "#00F2FE"],
            labels={"count": t["x_count"], "hook": ""},
        )
        fig_hooks.update_traces(textposition="outside", cliponaxis=False)
        fig_hooks.update_layout(
            margin=dict(l=10, r=45, t=20, b=10),
            height=380,
            coloraxis_showscale=False,
            xaxis=dict(
                nticks=6,
                range=[0, max(1, hook_counts["count"].max()) * 1.15],
                gridcolor="rgba(255,255,255,0.08)",
                zeroline=False,
            ),
            yaxis=dict(automargin=True),
        )
        st.plotly_chart(fig_hooks, use_container_width=True)

# --- SEKME 2: GÖRSEL FORMAT KÜTÜPHANESİ & SWIPE FILE ---
with tab2:
    only_saved = st.toggle(t["only_saved"], value=False)
    if only_saved:
        saved_items = list(st.session_state["swipe_file"].values())
        display_df = pd.DataFrame(saved_items) if saved_items else pd.DataFrame()
    else:
        display_df = filtered_df.reset_index(drop=True)

    if display_df.empty:
        st.info(t["swipe_empty"])
    else:
        grid_cols = st.columns(2, gap="medium")
        for idx, row in display_df.iterrows():
            vid_key = str(row.get("id", f"lib_{idx}_{row['video_title'][:20]}"))
            is_tt = str(row["platform"]).lower() == "tiktok"
            badge_cls = "badge-tt" if is_tt else "badge-ig"
            loc_hook = row.get("localized_hook") or translate_hook_type(row["hook_type"], t["code"])
            bp_steps = row["montage_blueprint"] if isinstance(row["montage_blueprint"], list) else []
            bp_html = "".join(f"<li style='margin-bottom:3px;'>{html.escape(str(s))}</li>" for s in bp_steps[:4])

            with grid_cols[idx % 2]:
                st.markdown(f"""
                    <div class="format-card">
                        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
                            <span class="{badge_cls}">{str(row['platform']).upper()} • {row['niche']}</span>
                            <span class="badge-outlier">🔥 {row['outlier_score']}x • 👁️ {int(row['views']):,}</span>
                        </div>
                        <div style="font-weight:700;font-size:16px;margin-bottom:6px;">
                            {html.escape(str(row['video_title'])[:95])}
                        </div>
                        <div style="font-size:13px;color:#00F2FE;margin-bottom:8px;">
                            🪝 {loc_hook} &nbsp;|&nbsp; ✂️ {row['total_cuts']} {t['cuts']} ({row['avg_scene_duration']}s) &nbsp;|&nbsp; ⚡ {t['first_3s']}: {row['first_3s_cuts']}
                        </div>
                        <div style="font-size:13px;color:#CBD5E1;margin-bottom:8px;">
                            {html.escape(str(row['summary_text']))}
                        </div>
                        <ul style="font-size:12px;color:#94A3B8;padding-left:18px;margin-bottom:4px;">
                            {bp_html}
                        </ul>
                    </div>
                """, unsafe_allow_html=True)

                b1, b2 = st.columns([3, 2])
                if b1.button(t["use_in_studio"], key=f"lib_adapt_{vid_key}", use_container_width=True):
                    st.session_state["studio_template"] = row.to_dict()
                    st.toast(f"{t['studio_loaded']} {row['video_title'][:35]}...", icon="🎬")
                saved_flag = vid_key in st.session_state["swipe_file"]
                if b2.button(t["saved_swipe"] if saved_flag else t["save_swipe"], key=f"lib_save_{vid_key}", use_container_width=True):
                    if saved_flag:
                        del st.session_state["swipe_file"][vid_key]
                    else:
                        st.session_state["swipe_file"][vid_key] = row.to_dict()
                    st.rerun()

# --- SEKME 3: ÇEKİM STÜDYOSU & CANLI TELEPROMPTER ---
with tab3:
    tpl = st.session_state.get("studio_template")
    if tpl:
        sc1, sc2 = st.columns([4, 1])
        sc1.success(
            f"**{t['studio_loaded']}** [{str(tpl['platform']).upper()}] {tpl['video_title'][:70]} "
            f"(Outlier: {tpl['outlier_score']}x | {tpl['avg_scene_duration']}s/sahne)"
        )
        if sc2.button(t["studio_clear"], use_container_width=True):
            st.session_state["studio_template"] = None
            st.rerun()

    st_col1, st_col2 = st.columns([3, 1])
    user_topic = st_col1.text_input(t["studio_topic_lbl"], placeholder=t["studio_topic_ph"])
    target_sec = st_col2.selectbox(t["studio_duration_lbl"], ["15 sn", "25 sn", "35 sn", "45 sn", "60 sn"], index=1)

    if st.button(t["studio_btn"], type="primary"):
        if not user_topic.strip():
            st.warning(t["studio_warn"])
        elif not GEMINI_API_KEY:
            st.error("GEMINI_API_KEY eksik.")
        else:
            with st.spinner(t["studio_spin"]):
                try:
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
                        top_patterns = "\n".join(
                            f"- Hook: {r['localized_hook']} | Pace: {r['avg_scene_duration']}s | Strategy: {r['summary_text']}"
                            for _, r in top_quartile_df.head(4).iterrows()
                        )
                        ref_block = f"Use our top breakout radar patterns:\n{top_patterns}\n"

                    client = genai.Client(api_key=GEMINI_API_KEY)
                    studio_prompt = (
                        f"{ref_block}\n"
                        f"Creator Topic: '{user_topic}' | Target Length: {target_sec}.\n"
                        f"Return a clean JSON object with two keys:\n"
                        f"1) 'production_guide': Markdown formatted guide containing: "
                        f"3 scroll-stopping first-3-second hook variations (spoken + on-screen text), "
                        f"and a second-by-second camera angle / B-roll / cut table.\n"
                        f"2) 'teleprompter_script': Only the clean spoken voiceover lines separated by short paragraphs "
                        f"ready to be read aloud on a teleprompter (no stage directions or brackets).\n"
                        f"{t['ai_prompt_lang']}"
                    )
                    ai_resp = generate_safe_ai(client, studio_prompt)
                    raw_txt = ai_resp.text.strip()
                    if raw_txt.startswith("```"):
                        raw_txt = raw_txt.split("```")[1]
                        if raw_txt.startswith("json"):
                            raw_txt = raw_txt[4:]
                    parsed = json.loads(raw_txt.strip())
                    st.session_state["studio_guide_md"] = parsed.get("production_guide", "")
                    st.session_state["generated_tp_script"] = parsed.get("teleprompter_script", "")
                except Exception:
                    try:
                        fallback_resp = generate_safe_ai(
                            genai.Client(api_key=GEMINI_API_KEY),
                            f"Write a viral short-form script and second-by-second shot plan for '{user_topic}' ({target_sec}). {t['ai_prompt_lang']}",
                        )
                        st.session_state["studio_guide_md"] = fallback_resp.text
                        st.session_state["generated_tp_script"] = fallback_resp.text
                    except Exception:
                        st.warning(t["busy_err"])

    if st.session_state.get("studio_guide_md"):
        st.markdown(st.session_state["studio_guide_md"])

    st.subheader(t["tp_title"])
    active_script = st.session_state["generated_tp_script"] or t["tp_default_script"]
    edited_script = st.text_area("Teleprompter Metni / Script", value=active_script, height=130, label_visibility="collapsed")
    render_teleprompter_widget(edited_script, t)

# --- SEKME 4: RAKİP & KURGU KIYASLAMA TEŞHİSİ ---
with tab4:
    audit_tab1, audit_tab2 = st.tabs([t["audit_mode_quick"], t["audit_mode_video"]])

    with audit_tab1:
        q1, q2, q3 = st.columns(3)
        my_dur = q1.number_input(t["audit_dur"], min_value=5, max_value=180, value=25)
        my_f3 = q2.number_input(t["audit_f3"], min_value=0, max_value=15, value=1)
        my_tot = q3.number_input(t["audit_tot"], min_value=1, max_value=120, value=6)
        my_hook = st.text_input(t["audit_hook_txt"], placeholder="Örn: Bugün size harika bir yapay zeka aracından bahsedeceğim...")

        if st.button(t["audit_run_quick"], type="primary"):
            my_pace = round(my_dur / max(my_tot, 1), 2)
            bench_f3 = round(top_quartile_df["first_3s_cuts"].mean(), 1)
            bench_pace = round(winning_pace, 2)

            m_c1, m_c2, m_c3 = st.columns(3)
            m_c1.metric(
                t["first_3s"],
                f"{my_f3} {t['cuts']}",
                delta=f"{round(my_f3 - bench_f3, 1)} vs Rakip ({bench_f3})",
            )
            m_c2.metric(
                t["m_duration"],
                f"{my_pace} sn",
                delta=f"{round(bench_pace - my_pace, 2)} sn vs Rakip ({bench_pace}s)",
            )
            score = max(15, min(98, int(100 - max(0, (bench_f3 - my_f3) * 18) - max(0, (my_pace - bench_pace) * 15))))
            m_c3.metric("Viralite Hazırlık Skoru", f"{score} / 100")

            if my_f3 < bench_f3:
                st.error(
                    f"⚠️ **İlk 3 Saniye Kayıp Riski:** Nişindeki kazanan rakipler ilk 3 saniyede ortalama **{bench_f3} kesme** yaparken "
                    f"sen **{my_f3} kesmede** kalıyorsun. İlk 3 saniyeye en az {int(round(bench_f3))} görsel değişim veya zoom ekle."
                )
            else:
                st.success(f"✅ **İlk 3 Saniye Ritim Uyumu:** Açılış hızın nişindeki en iyi rakiplerle ({bench_f3} kesme) aynı seviyede.")

            if my_pace > bench_pace * 1.25:
                st.warning(
                    f"🐢 **Kurgu Hızı Yavaş:** Rakiplerin her **{bench_pace} saniyede** bir sahne değiştirirken senin sahnelerin ortalama "
                    f"**{my_pace} saniye** sürüyor. Ara kesmeleri sıklaştırarak izleyici tutma oranını artırabilirsin."
                )

            if my_hook.strip() and GEMINI_API_KEY:
                with st.spinner(t["audit_spin"]):
                    try:
                        client = genai.Client(api_key=GEMINI_API_KEY)
                        hook_fix_prompt = (
                            f"Analyze this short-form video opening hook: '{my_hook}'. "
                            f"Our niche's top performing hook style is '{winning_hook}' with {bench_f3} cuts in the first 3 seconds. "
                            f"Critique why this hook might lose viewers and rewrite 3 stronger hooks for the exact same topic. "
                            f"{t['ai_prompt_lang']}"
                        )
                        fix_resp = generate_safe_ai(client, hook_fix_prompt)
                        st.markdown(fix_resp.text)
                    except Exception:
                        st.warning(t["busy_err"])

    with audit_tab2:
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
                            client = genai.Client(api_key=GEMINI_API_KEY)
                            g_file = client.files.upload(file=tmp_path)
                            while g_file.state.name == "PROCESSING":
                                time.sleep(1)
                                g_file = client.files.get(name=g_file.name)

                            audit_prompt = (
                                f"Act as an elite viral short-form video editor. Watch and audit this uploaded video. "
                                f"Compare its pacing directly against our winning niche competitors: "
                                f"avg scene duration = {winning_pace:.2f}s, first 3s cuts = {winning_first3:.1f}, top hook = '{winning_hook}'. "
                                f"Provide: 1) Estimated Cut Count & Avg Scene Duration vs Competitors, 2) Virality Score out of 100, "
                                f"3) First 3-second hook diagnostic, and 4) Exact timestamps to add cuts, zooms, or B-roll. "
                                f"{t['ai_prompt_lang']}"
                            )
                            audit_resp = generate_safe_ai(client, [g_file, audit_prompt])
                            client.files.delete(name=g_file.name)
                            st.markdown(audit_resp.text)
                        except Exception:
                            st.warning(t["busy_err"])
                        finally:
                            if os.path.exists(tmp_path):
                                os.remove(tmp_path)

# --- SEKME 5: CANLI TREND & RAKİP TARAYICI ---
with tab5:
    render_live_search_tab(supabase, lang_code=t["code"])

# --- SEKME 6: NASIL ÇALIŞIR? / REHBER ---
with tab6:
    render_about_tab(lang_code=t["code"])
