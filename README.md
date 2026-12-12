⚡ TrendPulse AI

Viral Short-Form Video Production & Editing Blueprint Studio

Viral Kısa Video Üretim ve Kurgu Reçetesi Stüdyosu

🇬🇧 English | 🇹🇷 Türkçe

🇬🇧 English

TrendPulse AI transforms passive social media analytics into an active, end-to-end video production studio for TikTok and Instagram Reels creators. Instead of only showing view counts, it extracts the editing mathematics behind outlier videos—calculating cut frequency, first-3-second hook pacing, average scene duration, and second-by-second montage blueprints powered by Google Gemini.

✨ Key Features

🔥 Early Trend Radar: Tracks high-outlier videos (Views / Follower Ratio) across niches and highlights rising editing styles and hook structures before saturation.

📁 Format Library (Swipe File): Visual bookmarking system to save high-performing formats and inspect their exact pacing metrics.

🎬 Shooting Studio & Teleprompter: Interactive browser-based teleprompter and script adaptation studio that turns any viral blueprint into a ready-to-shoot script.

⚔️ Competitor & Pacing Diagnostics: Benchmarks your target pacing (first 3s cuts, average scene length) against top-performing creators in your niche.

🔍 Live Niche & Competitor Scanner: Real-time scraping of single/multiple hashtags (#space #nasa) or competitor handles (@username) on TikTok and Instagram Reels with instant Gemini montage breakdown.

🤖 Autonomous Hourly Worker: Automated GitHub Actions pipeline (daily_trends.yml) that continuously scrapes trending niches, runs AI analysis with automatic model fallback rotation, and stores deduplicated insights in Supabase.

🌍 Multi-Language Interface: Built-in support for Turkish (TR), English (EN), Arabic (AR), and Hindi (HI).

🏗️ Tech Stack & Architecture

Frontend & Studio UI: Streamlit (app/dashboard.py)

Live & Autonomous Scraping: Apify (clockworks/free-tiktok-scraper, apify/instagram-hashtag-scraper, apify/instagram-profile-scraper)

AI Video & Blueprint Engine: Google GenAI SDK (gemini-3.8-flash / gemini-2.5-flash fallback chain) with Structured Outputs (Pydantic)

Database: Supabase (PostgreSQL)

Automation: GitHub Actions (src/auto_worker.py)

📂 Project Structure

├── .github/workflows/
│   └── daily_trends.yml      # Hourly autonomous scraping & analysis workflow
├── app/
│   └── dashboard.py          # Main 5-tab Streamlit production suite
├── src/
│   ├── auto_worker.py        # Background worker for scheduled data ingestion
│   └── live_scanner.py       # Real-time niche & competitor scanner module
└── requirements.txt          # Python dependencies


🇹🇷 Türkçe

TrendPulse AI, TikTok ve Instagram Reels içerik üreticileri için pasif izlenme istatistiklerini uçtan uca çalışan bir video üretim stüdyosuna dönüştürür. Yalnızca izlenme sayılarını göstermek yerine viral videoların arkasındaki kurgu matematiğini çıkarır; Google Gemini desteğiyle sahne kesme sıklığını, ilk 3 saniye kanca ritmini, ortalama sahne süresini ve saniye saniye montaj reçetesini üretir.

✨ Temel Özellikler

🔥 Erken Trend Radarı: Nişlerdeki yüksek çarpanlı (İzlenme / Takipçi Oranı) videoları yakalar; yükselen kurgu stillerini ve kanca yapılarını trend doymadan önce gösterir.

📁 Format Kütüphanesi (Swipe File): Beğenilen viral formatları tek tıkla kaydetmenizi ve kurgu metriklerini incelemenizi sağlayan görsel arşiv.

🎬 Çekim Stüdyosu & Teleprompter: Seçilen viral kurgu reçetesini kendi konunuza uyarlayan ve tarayıcı içi etkileşimli prompter ile çekime hazır hale getiren stüdyo.

⚔️ Rakip & Kurgu Teşhisi: Hedeflediğiniz kurgu temposunu (ilk 3 saniye kesme sayısı, ortalama sahne süresi) nişinizdeki en başarılı rakiplerle kıyaslar.

🔍 Canlı Niş & Rakip Trend Tarayıcı: TikTok ve Instagram Reels üzerinde tekli/çoklu hashtag (#uzay #space) veya rakip hesap (@kullanici) taraması yaparak anında Gemini montaj dökümü çıkarır.

🤖 Otonom Saatlik Veri İşleyici: GitHub Actions (daily_trends.yml) üzerinden düzenli olarak trend nişleri tarayan, model yedekleme (fallback) mekanizmasıyla analiz eden ve Supabase'e aktaran arka plan servisi.

🌍 Çoklu Dil Desteği: Türkçe (TR), İngilizce (EN), Arapça (AR) ve Hintçe (HI) arayüz desteği.

🏗️ Teknoloji Yığını

Arayüz ve Stüdyo: Streamlit (app/dashboard.py)

Canlı ve Otonom Veri Çekimi: Apify (clockworks/free-tiktok-scraper, apify/instagram-hashtag-scraper, apify/instagram-profile-scraper)

Yapay Zeka Kurgu Analizi: Google GenAI SDK (gemini-3.8-flash / gemini-2.5-flash yedekli zincir) ve Pydantic yapılandırılmış çıktı

Veritabanı: Supabase (PostgreSQL)

Otomasyon: GitHub Actions (src/auto_worker.py)

👨‍💻 Geliştirici ve İletişim / Developer & Contact
Ad Soyad / Name: Ahmet Emek
GitHub: @ahmetemek
E-posta / Email: abdulemek07@gmail.com
Telefon / Phone: +90 530 127 58 07
