# ⚡ TrendPulse AI

**Viral Short-Form Video Production & Editing Blueprint Studio**  
*Viral Kısa Video Üretim ve Kurgu Reçetesi Stüdyosu*

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-Railway-00F2FE?style=for-the-badge)](https://web-production-24bb9336.up.railway.app/)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Gemini AI](https://img.shields.io/badge/Google_Gemini-3.8_Flash-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)

🌐 **Live Web App / Canlı Uygulama:** [https://web-production-24bb9336.up.railway.app/](https://web-production-24bb9336.up.railway.app/)

🇬🇧 [English](#-english) | 🇹🇷 [Türkçe](#-türkçe)

---

## 🇬🇧 English

**TrendPulse AI** transforms passive social media analytics into an active, end-to-end video production studio for **TikTok** and **Instagram Reels** creators. Instead of only showing view counts, it extracts the editing mathematics behind outlier videos—calculating cut frequency, first-3-second hook pacing, average scene duration, and second-by-second montage blueprints powered by **Google Gemini**.

### ✨ Key Features

* **🔥 Early Trend Radar:** Tracks high-outlier videos (*Views / Follower Ratio*) across niches and highlights rising editing styles, cut pacing, and hook structures before saturation.
* **🗂️ Format Library (Swipe File):** Persistent browser-based bookmarking system to save high-performing formats and inspect their second-by-second montage blueprints.
* **🎬 Shooting Studio & Live Teleprompter:** Interactive browser-based teleprompter (with adjustable scroll speed, font size, and mirror mode) and AI script adaptation studio that turns any viral blueprint into a ready-to-shoot script.
* **⚔️ Competitor & Pacing Diagnostics:** Benchmarks your target pacing (first 3s cuts, average scene duration, opening hook line) against top-performing creators, or analyzes uploaded **MP4/MOV** videos frame-by-frame via Gemini Vision.
* **🔍 Live Niche & Competitor Scanner:** Real-time asynchronous scraping of single/multiple hashtags (`#space #nasa`) or competitor handles (`@username`) on TikTok and Instagram Reels with instant Gemini montage breakdown and Supabase sync.
* **ℹ️ Interactive System Guide:** Built-in *How It Works* documentation tab explaining the 4-step virality engine, module workflows, and metrics glossary.
* **🤖 Autonomous Hourly Worker:** Automated GitHub Actions pipeline (`daily_trends.yml`) that continuously scrapes trending niches, runs AI analysis with automatic model fallback rotation, and stores deduplicated insights in Supabase.
* **🌍 Multi-Language & RTL Interface:** Instant client-side switching across **Turkish (TR)**, **English (EN)**, **Arabic (AR — full RTL)**, and **Hindi (HI)**.

### 🏗️ Tech Stack & Architecture

* **Web Application & REST API:** FastAPI (`main.py`) with asynchronous background job polling (`/api/jobs/{job_id}`) deployed on **Railway** via Docker.
* **Frontend Studio UI:** Responsive dark-mode SaaS interface built with **Tailwind CSS**, **Chart.js**, and **Marked.js** (`static/index.html`), plus a legacy Streamlit dashboard (`app/dashboard.py`).
* **Live & Autonomous Scraping:** Apify (`clockworks/free-tiktok-scraper`, `apify/instagram-hashtag-scraper`, `apify/instagram-profile-scraper`).
* **AI Video & Blueprint Engine:** Google GenAI SDK (`gemini-3.8-flash` / `gemini-3.6-flash` / `gemini-3.5-flash-lite` / `gemini-2.5-flash` fallback chain) with Structured Outputs (Pydantic).
* **Database:** Supabase (PostgreSQL) with platform + title deduplication.
* **Automation:** GitHub Actions (`src/auto_worker.py`).

### 📂 Project Structure

```text
├── .github/workflows/
│   └── daily_trends.yml      # Hourly autonomous scraping & analysis workflow
├── static/
│   └── index.html            # Modern 4-language (TR/EN/AR/HI) SaaS Web Studio UI
├── app/
│   └── dashboard.py          # Legacy Streamlit dashboard interface
├── src/
│   ├── auto_worker.py        # Background worker for scheduled data ingestion
│   ├── analyzer.py           # Multimodal AI video & cover frame analyzer
│   └── live_scanner.py       # Niche & competitor scraping helper module
├── main.py                   # FastAPI server, async job queue & Gemini/Apify endpoints
├── Dockerfile                # Production container configuration for Railway
└── requirements.txt          # Python dependencies
```
🇹🇷 Türkçe
TrendPulse AI, TikTok ve Instagram Reels içerik üreticileri için pasif izlenme istatistiklerini uçtan uca çalışan modern bir video üretim stüdyosuna dönüştürür. Yalnızca izlenme sayılarını göstermek yerine viral videoların arkasındaki kurgu matematiğini çıkarır; Google Gemini desteğiyle sahne kesme sıklığını, ilk 3 saniye kanca ritmini, ortalama sahne süresini ve saniye saniye montaj reçetesini üretir.

✨ Temel Özellikler
🔥 Erken Trend Radarı: Nişlerdeki yüksek çarpanlı (İzlenme / Takipçi Oranı) videoları yakalar; yükselen kurgu stillerini, kesme hızını ve kanca yapılarını trend doymadan önce gösterir.

🗂️ Format Kütüphanesi (Swipe File): Beğenilen viral formatları tarayıcı hafızasında kalıcı olarak kaydetmenizi ve saniye saniye kurgu dökümlerini incelemenizi sağlayan görsel arşiv.

🎬 Çekim Stüdyosu & Canlı Teleprompter: Seçilen viral kurgu reçetesini kendi konunuza uyarlayan ve akış hızı, yazı boyutu ile ayna modu ayarlanabilen etkileşimli tarayıcı prompterı sunan çekim stüdyosu.

⚔️ Rakip & Kurgu Teşhisi: Hedeflediğiniz kurgu temposunu (ilk 3 saniye kesme sayısı, ortalama sahne süresi ve kanca cümlesi) nişinizdeki en başarılı rakiplerle kıyaslar veya yüklediğiniz MP4/MOV videolarını Gemini Vision ile saniye saniye analiz eder.

🔍 Canlı Niş & Rakip Trend Tarayıcı: TikTok ve Instagram Reels üzerinde tekli/çoklu hashtag (#uzay #space #nasa) veya rakip hesap (@kullanici) taramasını arka plan kuyruğu üzerinden zaman aşımına takılmadan çalıştırır ve sonuçları Supabase'e kaydeder.

ℹ️ Etkileşimli Sistem Rehberi: 4 adımlı viralite motorunu, modüllerin kullanımını ve temel metrikler sözlüğünü açıklayan dahili Nasıl Çalışır? sekmesi.

🤖 Otonom Saatlik Veri İşleyici: GitHub Actions (daily_trends.yml) üzerinden düzenli olarak trend nişleri tarayan, model yedekleme (fallback) mekanizmasıyla analiz eden ve tekrarları temizleyerek Supabase'e aktaran arka plan servisi.

🌍 Çoklu Dil & RTL Desteği: Türkçe (TR), İngilizce (EN), Arapça (AR — tam RTL) ve Hintçe (HI) arasında sayfa yenilenmeden anlık geçiş.

🏗️ Teknoloji Yığını ve Mimari
Web Uygulaması ve REST API: Docker üzerinden Railway üzerinde yayınlanan, asenkron arka plan görev kuyruğuna (/api/jobs/{job_id}) sahip FastAPI (main.py).

Ön Yüz Stüdyo Arayüzü: Tailwind CSS, Chart.js ve Marked.js ile geliştirilmiş koyu temalı SaaS web arayüzü (static/index.html) ve ek Streamlit arayüzü (app/dashboard.py).

Canlı ve Otonom Veri Çekimi: Apify (clockworks/free-tiktok-scraper, apify/instagram-hashtag-scraper, apify/instagram-profile-scraper).

Yapay Zeka Kurgu Motoru: Google GenAI SDK (gemini-3.8-flash / gemini-3.6-flash / gemini-3.5-flash-lite / gemini-2.5-flash yedekli zincir) ve Pydantic yapılandırılmış çıktı.

Veritabanı: Supabase (PostgreSQL).

Otomasyon: GitHub Actions (src/auto_worker.py).

👨‍💻 Geliştirici ve İletişim / Developer & Contact
Ad Soyad / Name: Ahmet Emek

Canlı Uygulama / Live App: https://web-production-24bb9336.up.railway.app/

GitHub: @ahmetemek

E-posta / Email: abdulemek07@gmail.com

Telefon / Phone: +90 530 127 58 07
