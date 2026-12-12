import streamlit as st


def render_about_tab(lang_code: str = "tr"):
    content = {
        "tr": {
            "hero_title": "ℹ️ TrendPulse AI Nedir & Nasıl Çalışır?",
            "hero_sub": "TrendPulse AI; TikTok ve Instagram Reels üzerindeki viral kısa videoları yalnızca izlenme sayılarına göre listeleyen pasif bir analiz aracı değil, videoların kurgu matematiğini çözüp çekime hazır senaryoya dönüştüren uçtan uca bir içerik üretim stüdyosudur.",
            "pipeline_header": "⚙️ Sistem Mimarisi: 4 Adımda Viralite Mühendisliği",
            "steps": [
                (
                    "1. Otonom & Canlı Veri Toplama",
                    "Arka planda çalışan zamanlayıcı (GitHub Actions) ve Apify veri motorları her saat belirlenen nişlerden yüksek etkileşimli TikTok ve Reels videolarını toplar. Dilerseniz Canlı Trend Ara sekmesinden anlık hashtag veya rakip analizi de başlatabilirsiniz.",
                ),
                (
                    "2. Çok Modlu Yapay Zeka Analizi",
                    "Toplanan videoların kapak kareleri, açıklamaları, süreleri ve etkileşim oranları Gemini AI tarafından incelenir. İlk 3 saniyedeki kanca türü, sahne geçiş sıklığı ve kurgu ritmi çıkarılır.",
                ),
                (
                    "3. Aykırı Değer (Outlier) Matematiği",
                    "Bir videonun büyük bir hesaptan geldiği için mi yoksa formatı gerçekten güçlü olduğu için mi izlendiğini ayırt etmek amacıyla izlenme sayısı takipçi tabanına oranlanır (Outlier Çarpanı).",
                ),
                (
                    "4. Çekim Stüdyosu & Uygulama",
                    "Beğendiğiniz herhangi bir viral format tek tıkla Çekim Stüdyosuna aktarılır; kendi konunuza uyarlanmış senaryoya dönüşür ve tarayıcı içi teleprompter ile doğrudan kayda hazır hale gelir.",
                ),
            ],
            "modules_header": "🧭 Stüdyo Modülleri Rehberi",
            "modules": [
                (
                    "🔥 Erken Trend Radarı",
                    "Veritabanındaki en yüksek çarpanlı viral videoları listeler. Kategori ve platform filtreleriyle nişinizde yükselen kurgu kalıplarını keşfedebilir, beğendiklerinizi Swipe File'a kaydedebilir veya doğrudan stüdyoya gönderebilirsiniz.",
                ),
                (
                    "📁 Format Kütüphanesi (Swipe File)",
                    "İleride kullanmak üzere yıldızladığınız başarılı video formatlarının toplandığı kişisel ilham arşivinizi yönetmenizi sağlar.",
                ),
                (
                    "🎬 Çekim Stüdyosu & Teleprompter",
                    "Seçilen bir viral videonun saniye saniye kurgu reçetesini kendi nişinize uyarlar. Okuma hızı (WPM) ve yazı boyutu ayarlanabilen kayan ekranlı teleprompter ile çekim yapmanızı kolaylaştırır.",
                ),
                (
                    "⚔️ Rakip & Kurgu Teşhisi",
                    "Kendi video sürenizi ve planladığınız sahne kesme sayısını sektördeki viral ortalamalarla kıyaslar; videonuzun temposunun yavaş kalıp kalmadığını teşhis eder.",
                ),
                (
                    "🔍 Canlı Trend Ara",
                    "Tekli veya çoklu hashtag (#uzay #space #nasa) ya da rakip kullanıcı adı girerek Apify üzerinden anlık veri çekmenizi ve sonuçları kalıcı olarak veritabanına eklemenizi sağlar.",
                ),
            ],
            "metrics_header": "📊 Temel Metrikler Sözlüğü",
            "metrics": [
                (
                    "🔥 Outlier Skoru (Viral Çarpan)",
                    "Videonun izlenme sayısının hesabın takipçi sayısına oranıdır. Örneğin 10x ve üzeri bir çarpan, videonun hesap büyüklüğünden bağımsız olarak kurgu ve kanca gücüyle keşfete düştüğünü gösterir.",
                ),
                (
                    "⚡ İlk 3 Saniye Kesmesi",
                    "İzleyicinin videoyu kaydırmadan durmasını sağlayan ilk 3 saniyedeki görsel sahne/açı değişimi sayısıdır. Yüksek tutunma için genellikle 2–3 kesme idealdir.",
                ),
                (
                    "⏱️ Ort. Sahne Süresi (Tempo)",
                    "Toplam video süresinin toplam sahne kesme sayısına bölünmesiyle bulunur. Süre ne kadar kısaysa videonun görsel temposu o kadar dinamiktir.",
                ),
                (
                    "🪝 Kanca Türü (Hook Type)",
                    "İzleyiciyi ilk saniyede yakalayan psikolojik tetikleyicidir (Örn: Merak ve Şok, Karşılaştırma, Hata Gösterimi, Sonuçtan Başlama).",
                ),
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
            "hero_sub": "TrendPulse AI is not a passive analytics dashboard—it is an end-to-end short-form video production studio that reverse-engineers viral TikTok and Instagram Reels editing math into ready-to-shoot scripts.",
            "pipeline_header": "⚙️ System Architecture: 4-Step Virality Engine",
            "steps": [
                (
                    "1. Autonomous & Live Data Harvesting",
                    "An automated background worker and Apify scrapers collect high-performing TikTok and Reels videos hourly. You can also trigger on-demand hashtag or competitor scans anytime.",
                ),
                (
                    "2. Multimodal AI Blueprint Extraction",
                    "Gemini AI analyzes cover frames, captions, pacing, and engagement metrics to extract the first-3-second hook type, cut density, and second-by-second montage structure.",
                ),
                (
                    "3. Outlier Multiplier Math",
                    "Views are benchmarked against creator follower counts to separate true format-driven virality from large-account reach.",
                ),
                (
                    "4. Studio Adaptation & Teleprompter",
                    "Any viral blueprint can be sent to the Shooting Studio in one click, adapted to your topic, and recorded using the built-in browser teleprompter.",
                ),
            ],
            "modules_header": "🧭 Studio Modules Guide",
            "modules": [
                ("🔥 Early Trend Radar", "Discover top-performing viral formats filtered by platform and niche."),
                ("📁 Format Library (Swipe File)", "Save and organize your favorite winning video blueprints for future shoots."),
                ("🎬 Shooting Studio & Teleprompter", "Rewrite viral structures for your own niche and record with adjustable WPM teleprompter scrolling."),
                ("⚔️ Competitor & Editing Audit", "Benchmark your planned video duration and cut count against viral niche averages."),
                ("🔍 Live Trend Search", "Run real-time multi-hashtag or competitor handle scans and save new insights directly to the database."),
            ],
            "metrics_header": "📊 Key Metrics Glossary",
            "metrics": [
                ("🔥 Outlier Score", "Ratio of video views to account followers. Scores above 10x indicate strong format-driven reach."),
                ("⚡ First 3s Cuts", "Number of visual scene changes in the opening 3 seconds to stop viewer scroll."),
                ("⏱️ Avg. Scene Duration", "Total duration divided by total cuts—measures overall editing speed and pacing."),
                ("🪝 Hook Type", "The psychological trigger used in the opening seconds (e.g., Curiosity & Shock, Bold Claim, Visual Contrast)."),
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
            "hero_sub": "TrendPulse AI هو استوديو متكامل لإنتاج الفيديوهات القصيرة يقوم بتحليل رياضيات المونتاج للفيديوهات الفيروسية على TikTok و Instagram Reels وتحويلها إلى نصوص جاهزة للتصوير.",
            "pipeline_header": "⚙️ آلية العمل في 4 خطوات",
            "steps": [
                ("1. جمع البيانات التلقائي والمباشر", "يقوم النظام بسحب أحدث الفيديوهات الرائجة كل ساعة عبر Apify، مع إمكانية البحث الفوري بالهاشتاغ أو اسم المنافس."),
                ("2. تحليل الذكاء الاصطناعي للمونتاج", "يحلل Gemini AI الصور المصغرة والنصوص والإيقاع لاستخراج خطاف الثواني الثلاث الأولى ومخطط المونتاج."),
                ("3. معادلة المضاعف (Outlier Score)", "مقارنة المشاهدات بعدد المتابعين لاكتشاف الفيديوهات التي نجحت بفضل قوة الفكرة والمونتاج."),
                ("4. استوديو التصوير والتلقين", "تحويل أي قالب ناجح إلى سيناريو مخصص لمجالك مع شاشة تلقين (Teleprompter) مدمجة."),
            ],
            "modules_header": "🧭 دليل أقسام المنصة",
            "modules": [
                ("🔥 رادار الترند المبكر", "استكشاف أقوى الفيديوهات الفيروسية حسب المنصة والمجال."),
                ("📁 مكتبة القوالب (Swipe File)", "حفظ القوالب المفضلة للرجوع إليها أثناء التصوير."),
                ("🎬 استوديو التصوير والتلقين", "تخصيص السيناريو والتصوير باستخدام شاشة التلقين الذكية."),
                ("⚔️ فحص المنافسين والمونتاج", "مقارنة سرعة مونتاج فيديوهاتك بمتوسط الفيديوهات الناجحة."),
                ("🔍 البحث المباشر", "فحص هاشتاغات متعددة أو حسابات منافسين بشكل فوري."),
            ],
            "metrics_header": "📊 قاموس المؤشرات الأساسية",
            "metrics": [
                ("🔥 مضاعف الانتشار (Outlier)", "نسبة المشاهدات إلى عدد المتابعين؛ كلما ارتفعت دلّت على قوة الفورمات."),
                ("⚡ قطوع أول 3 ثوانٍ", "عدد تغييرات المشهد في أول 3 ثوانٍ لجذب انتباه المشاهد."),
                ("⏱️ متوسط مدة المشهد", "إجمالي مدة الفيديو مقسوماً على عدد القطوع لقياس سرعة الإيقاع."),
                ("🪝 نوع الخطاف (Hook)", "الأسلوب النفسي المستخدم في بداية الفيديو لمنع التمرير."),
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
                ("1. ऑटोमेटिक और लाइव डेटा कलेक्शन", "बैकग्राउंड वर्कर और Apify हर घंटे ट्रेंडिंग वीडियो इकट्ठा करते हैं, और आप लाइव स्कैनर से तुरंत सर्च भी कर सकते हैं।"),
                ("2. मल्टीमॉडल AI एडिटिंग विश्लेषण", "Gemini AI थंबनेल, कैप्शन और पेसिंग का विश्लेषण करके पहले 3 सेकंड का हुक और सेकंड-दर-सेकंड एडिटिंग ब्लूप्रिंट निकालता है।"),
                ("3. आउटलायर मल्टीप्लायर गणित", "व्यूज़ की तुलना फॉलोअर्स से करके असली फॉर्मेट-आधारित वायरल वीडियो की पहचान की जाती है।"),
                ("4. शूटिंग स्टूडियो और टेलीप्रॉम्प्टर", "किसी भी वायरल फॉर्मेट को एक क्लिक में अपने विषय के अनुसार बदलें और इन-बिल्ट टेलीप्रॉम्प्टर से रिकॉर्ड करें।"),
            ],
            "modules_header": "🧭 स्टूडियो मॉड्यूल गाइड",
            "modules": [
                ("🔥 अर्ली ट्रेंड रडार", "प्लेटफ़ॉर्म और निश के अनुसार शीर्ष वायरल फॉर्मेट खोजें।"),
                ("📁 फॉर्मेट लाइब्रेरी (Swipe File)", "भविष्य की शूटिंग के लिए अपने पसंदीदा ब्लूप्रिंट सेव करें।"),
                ("🎬 शूटिंग स्टूडियो और टेलीप्रॉम्प्टर", "वायरल स्क्रिप्ट को अपने विषय में बदलें और एडजस्टेबल स्पीड टेलीप्रॉम्प्टर से शूट करें।"),
                ("⚔️ प्रतिद्वंद्वी और एडिटिंग ऑडिट", "अपने वीडियो की अवधि और कट्स की तुलना वायरल औसत से करें।"),
                ("🔍 लाइव ट्रेंड सर्च", "एक साथ कई हैशटैग या प्रतिद्वंद्वी अकाउंट स्कैन करें।"),
            ],
            "metrics_header": "📊 मुख्य मेट्रिक्स शब्दकोश",
            "metrics": [
                ("🔥 आउटलायर स्कोर", "वीडियो व्यूज़ और फॉलोअर्स का अनुपात। 10x+ स्कोर मजबूत वायरल फॉर्मेट दर्शाता है।"),
                ("⚡ पहले 3 सेकंड के कट्स", "दर्शकों को रोकने के लिए शुरुआती 3 सेकंड में दृश्य बदलावों की संख्या।"),
                ("⏱️ औसत सीन अवधि", "कुल अवधि को कुल कट्स से विभाजित करने पर प्राप्त एडिटिंग गति।"),
                ("🪝 हुक प्रकार", "शुरुआती सेकंड में इस्तेमाल किया गया मनोवैज्ञानिक ट्रिगर।"),
            ],
            "tips_header": "💡 त्वरित उपयोग सुझाव",
            "tips": [
                "**मल्टी-हैशटैग सर्च:** लाइव सर्च में `#space #nasa` जैसे कई टैग एक साथ दर्ज करें।",
                "**वन-क्लिक एडैप्टेशन:** किसी भी कार्ड पर स्टूडियो बटन दबाकर ब्लूप्रिंट को सीधे टेलीप्रॉम्प्टर में भेजें।",
            ],
        },
    }

    t = content.get(lang_code, content["en"])

    st.subheader(t["hero_title"])
    st.info(t["hero_sub"])

    st.markdown(f"### {t['pipeline_header']}")
    cols = st.columns(2)
    for idx, (title, desc) in enumerate(t["steps"]):
        with cols[idx % 2]:
            with st.container(border=True):
                st.markdown(f"**{title}**")
                st.caption(desc)

    st.markdown(f"### {t['modules_header']}")
    for mod_title, mod_desc in t["modules"]:
        with st.container(border=True):
            st.markdown(f"**{mod_title}**")
            st.write(mod_desc)

    st.markdown(f"### {t['metrics_header']}")
    m_cols = st.columns(2)
    for idx, (m_title, m_desc) in enumerate(t["metrics"]):
        with m_cols[idx % 2]:
            with st.container(border=True):
                st.markdown(f"**{m_title}**")
                st.caption(m_desc)

    st.markdown(f"### {t['tips_header']}")
    for tip in t["tips"]:
        st.markdown(f"- {tip}")
