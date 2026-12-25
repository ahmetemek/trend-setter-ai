<!DOCTYPE html>
<html lang="tr" dir="ltr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>TrendPulse AI — Trend Setter & Studio</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
  <style>
    body {
      background-color: #070B14;
      color: #F8FAFC;
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }
    .glass-card {
      background: rgba(15, 23, 42, 0.74);
      border: 1px solid rgba(148, 163, 184, 0.16);
      backdrop-filter: blur(12px);
    }
    .radar-banner {
      background: linear-gradient(135deg, rgba(0, 242, 254, 0.12) 0%, rgba(255, 42, 133, 0.12) 100%);
      border: 1px solid rgba(0, 242, 254, 0.35);
    }
    .tab-btn.active {
      background: linear-gradient(90deg, rgba(0, 242, 254, 0.18), rgba(255, 42, 133, 0.15));
      border-color: #00F2FE;
      color: #00F2FE;
    }
    .markdown-body h1, .markdown-body h2, .markdown-body h3 {
      font-weight: 700;
      margin-top: 1rem;
      margin-bottom: 0.5rem;
      color: #00F2FE;
    }
    .markdown-body p { margin-bottom: 0.65rem; line-height: 1.6; color: #E2E8F0; }
    .markdown-body ul, .markdown-body ol { padding-inline-start: 1.4rem; margin-bottom: 0.75rem; list-style-type: disc; }
    .markdown-body table { width: 100%; border-collapse: collapse; margin: 1rem 0; font-size: 0.88rem; }
    .markdown-body th, .markdown-body td { border: 1px solid #1E293B; padding: 8px 10px; text-align: start; }
    .markdown-body th { background: #0F172A; color: #00F2FE; }
    ::-webkit-scrollbar { width: 7px; height: 7px; }
    ::-webkit-scrollbar-track { background: #070B14; }
    ::-webkit-scrollbar-thumb { background: #1E293B; border-radius: 4px; }
  </style>
</head>
<body class="min-h-screen flex flex-col">

  <!-- TOP NAVBAR -->
  <header class="sticky top-0 z-40 border-b border-slate-800/80 bg-[#070B14]/90 backdrop-blur-md">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 py-3.5 flex flex-wrap items-center justify-between gap-4">
      <div>
        <div class="flex items-center gap-2.5">
          <span class="inline-flex items-center justify-center w-8 h-8 rounded-lg bg-cyan-400/15 text-cyan-300 font-bold text-lg">⚡</span>
          <h1 id="uiTitle" class="text-lg sm:text-xl font-extrabold tracking-tight text-white">TrendPulse AI</h1>
        </div>
        <p id="uiSubtitle" class="text-xs sm:text-sm text-slate-400 mt-0.5"></p>
      </div>

      <div class="flex items-center gap-3">
        <button onclick="fetchData(true)" id="refreshBtn" class="px-3 py-2 rounded-xl bg-slate-800/90 hover:bg-slate-700 border border-slate-700 text-xs font-semibold text-slate-200 transition">
          ↻
        </button>
        <div class="flex items-center gap-2 bg-slate-900 border border-slate-700/80 rounded-xl px-3 py-1.5">
          <span class="text-sm">🌐</span>
          <select id="langSelect" onchange="changeLanguage(this.value)" class="bg-transparent text-sm font-semibold text-slate-100 focus:outline-none cursor-pointer">
            <option value="tr" class="bg-slate-900">Türkçe</option>
            <option value="en" class="bg-slate-900">English</option>
            <option value="ar" class="bg-slate-900">العربية</option>
            <option value="hi" class="bg-slate-900">हिन्दी</option>
          </select>
        </div>
      </div>
    </div>
  </header>

  <main class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 py-6 space-y-6">

    <!-- GLOBAL FILTER BAR -->
    <section class="glass-card rounded-2xl p-4 flex flex-col lg:flex-row lg:items-center justify-between gap-4">
      <div class="flex flex-wrap items-center gap-2">
        <span id="lblPlatform" class="text-xs font-bold uppercase tracking-wider text-slate-400 me-1">Platform:</span>
        <div id="platformFilters" class="flex flex-wrap gap-2"></div>
      </div>
      <div class="flex flex-wrap items-center gap-2">
        <span id="lblNiche" class="text-xs font-bold uppercase tracking-wider text-slate-400 me-1">Niche:</span>
        <div id="nicheFilters" class="flex flex-wrap gap-1.5 max-h-24 overflow-y-auto"></div>
      </div>
    </section>

    <!-- EARLY TREND SIGNAL BANNER -->
    <section class="radar-banner rounded-2xl p-4 sm:p-5">
      <div id="radarBannerTitle" class="text-xs sm:text-sm font-extrabold tracking-wide text-cyan-300 mb-2.5"></div>
      <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 text-sm sm:text-base">
        <div>🎯 <strong id="lblHookWin" class="text-slate-200"></strong>: <span id="valHookWin" class="text-amber-300 font-bold">-</span></div>
        <div>⚡ <strong id="lblPaceWin" class="text-slate-200"></strong>: <span id="valPaceWin" class="text-cyan-300 font-bold">-</span></div>
        <div>✂️ <strong id="lblFirst3Win" class="text-slate-200"></strong>: <span id="valFirst3Win" class="text-pink-400 font-bold">-</span></div>
      </div>
    </section>

    <!-- 4 KPI CARDS -->
    <section class="grid grid-cols-2 lg:grid-cols-4 gap-4">
      <div class="glass-card rounded-2xl p-4">
        <div id="kpiLabelVideos" class="text-xs text-slate-400 font-medium"></div>
        <div id="kpiValVideos" class="text-2xl sm:text-3xl font-extrabold text-white mt-1">0</div>
      </div>
      <div class="glass-card rounded-2xl p-4">
        <div id="kpiLabelOutlier" class="text-xs text-slate-400 font-medium"></div>
        <div id="kpiValOutlier" class="text-2xl sm:text-3xl font-extrabold text-amber-300 mt-1">0x</div>
      </div>
      <div class="glass-card rounded-2xl p-4">
        <div id="kpiLabelCuts" class="text-xs text-slate-400 font-medium"></div>
        <div id="kpiValCuts" class="text-2xl sm:text-3xl font-extrabold text-pink-400 mt-1">0</div>
      </div>
      <div class="glass-card rounded-2xl p-4">
        <div id="kpiLabelDuration" class="text-xs text-slate-400 font-medium"></div>
        <div id="kpiValDuration" class="text-2xl sm:text-3xl font-extrabold text-cyan-300 mt-1">0s</div>
      </div>
    </section>

    <!-- NAVIGATION TABS -->
    <nav class="flex overflow-x-auto gap-2 pb-1 border-b border-slate-800">
      <button onclick="switchTab('radar')" id="tabBtn-radar" class="tab-btn active whitespace-nowrap px-4 py-2.5 rounded-xl border border-slate-800 text-sm font-bold transition"></button>
      <button onclick="switchTab('swipe')" id="tabBtn-swipe" class="tab-btn whitespace-nowrap px-4 py-2.5 rounded-xl border border-slate-800 text-slate-300 hover:text-white text-sm font-bold transition"></button>
      <button onclick="switchTab('studio')" id="tabBtn-studio" class="tab-btn whitespace-nowrap px-4 py-2.5 rounded-xl border border-slate-800 text-slate-300 hover:text-white text-sm font-bold transition"></button>
      <button onclick="switchTab('audit')" id="tabBtn-audit" class="tab-btn whitespace-nowrap px-4 py-2.5 rounded-xl border border-slate-800 text-slate-300 hover:text-white text-sm font-bold transition"></button>
      <button onclick="switchTab('live')" id="tabBtn-live" class="tab-btn whitespace-nowrap px-4 py-2.5 rounded-xl border border-slate-800 text-slate-300 hover:text-white text-sm font-bold transition"></button>
      <button onclick="switchTab('about')" id="tabBtn-about" class="tab-btn whitespace-nowrap px-4 py-2.5 rounded-xl border border-slate-800 text-slate-300 hover:text-white text-sm font-bold transition"></button>
    </nav>

    <!-- TAB 1: EARLY TREND RADAR -->
    <section id="tab-radar" class="tab-panel space-y-6">
      <div>
        <h2 id="breakoutHeader" class="text-lg sm:text-xl font-bold text-white"></h2>
        <p id="breakoutSub" class="text-xs sm:text-sm text-slate-400 mt-0.5"></p>
      </div>
      <div id="breakoutGrid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4"></div>

      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 pt-2">
        <div class="glass-card rounded-2xl p-5">
          <h3 id="chart1Title" class="text-base font-bold text-white mb-3"></h3>
          <div class="h-80"><canvas id="paceChart"></canvas></div>
        </div>
        <div class="glass-card rounded-2xl p-5">
          <h3 id="chart2Title" class="text-base font-bold text-white mb-3"></h3>
          <div class="h-80"><canvas id="hooksChart"></canvas></div>
        </div>
      </div>
    </section>

    <!-- TAB 2: SWIPE FILE / FORMAT LIBRARY -->
    <section id="tab-swipe" class="tab-panel hidden space-y-5">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <label class="inline-flex items-center gap-2.5 cursor-pointer bg-slate-900 border border-slate-700 px-4 py-2 rounded-xl text-sm font-semibold">
          <input type="checkbox" id="onlySavedToggle" onchange="renderSwipeLibrary()" class="w-4 h-4 accent-cyan-400" />
          <span id="lblOnlySaved"></span>
        </label>
        <span id="swipeCountBadge" class="text-xs font-bold px-3 py-1.5 rounded-full bg-amber-400/15 text-amber-300"></span>
      </div>
      <div id="swipeEmptyMsg" class="hidden glass-card rounded-2xl p-6 text-center text-slate-300 text-sm"></div>
      <div id="libraryGrid" class="grid grid-cols-1 md:grid-cols-2 gap-4"></div>
    </section>

    <!-- TAB 3: SHOOTING STUDIO & TELEPROMPTER -->
    <section id="tab-studio" class="tab-panel hidden space-y-6">
      <div id="studioLoadedBanner" class="hidden bg-emerald-500/15 border border-emerald-400/40 rounded-2xl p-4 flex flex-wrap items-center justify-between gap-3">
        <div id="studioLoadedText" class="text-sm text-emerald-200 font-medium"></div>
        <button onclick="clearStudioTemplate()" id="studioClearBtn" class="px-3 py-1.5 rounded-xl bg-slate-900 hover:bg-slate-800 border border-slate-700 text-xs font-bold text-slate-200"></button>
      </div>

      <div class="glass-card rounded-2xl p-5 space-y-4">
        <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div class="md:col-span-3">
            <label id="studioTopicLbl" class="block text-xs font-bold text-slate-300 mb-1.5"></label>
            <input type="text" id="studioTopicInput" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-4 py-2.5 text-sm text-white focus:outline-none focus:border-cyan-400" />
          </div>
          <div>
            <label id="studioDurLbl" class="block text-xs font-bold text-slate-300 mb-1.5"></label>
            <select id="studioDurSelect" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2.5 text-sm text-white focus:outline-none focus:border-cyan-400">
              <option value="15 sn">15 sn</option>
              <option value="25 sn" selected>25 sn</option>
              <option value="35 sn">35 sn</option>
              <option value="45 sn">45 sn</option>
              <option value="60 sn">60 sn</option>
            </select>
          </div>
        </div>
        <button onclick="generateStudioScript()" id="studioGenBtn" class="px-5 py-2.5 rounded-xl bg-gradient-to-r from-cyan-400 to-blue-500 hover:opacity-95 text-slate-950 font-extrabold text-sm transition"></button>
        <div id="studioStatus" class="hidden text-sm text-cyan-300 font-medium"></div>
        <div id="studioGuideOutput" class="hidden markdown-body bg-slate-950/70 border border-slate-800 rounded-xl p-5 text-sm"></div>
      </div>

      <!-- TELEPROMPTER -->
      <div class="glass-card rounded-2xl p-5 space-y-4">
        <h3 id="tpTitle" class="text-base sm:text-lg font-bold text-white"></h3>
        <textarea id="tpEditor" rows="4" oninput="syncTeleprompterText()" class="w-full bg-slate-950 border border-slate-700 rounded-xl p-3 text-sm text-slate-100 focus:outline-none focus:border-cyan-400"></textarea>

        <div class="bg-[#0B0F19] border border-slate-800 rounded-2xl p-4">
          <div class="flex flex-wrap items-center justify-between gap-3 pb-3 mb-3 border-b border-slate-800">
            <div class="flex flex-wrap items-center gap-2">
              <button id="tpPlayBtn" onclick="toggleTpPlay()" class="px-4 py-2 rounded-xl bg-cyan-400 text-slate-950 font-extrabold text-xs"></button>
              <button id="tpResetBtn" onclick="resetTpScroll()" class="px-3 py-2 rounded-xl bg-slate-800 text-slate-200 border border-slate-700 font-bold text-xs"></button>
              <label class="inline-flex items-center gap-1.5 text-xs text-slate-400 cursor-pointer ms-2">
                <input type="checkbox" id="tpMirror" onchange="toggleTpMirror()" class="accent-cyan-400" />
                <span id="tpMirrorLbl"></span>
              </label>
            </div>
            <div class="flex flex-wrap items-center gap-4 text-xs text-slate-300">
              <label><span id="tpSpeedLbl"></span>: <input type="range" id="tpSpeed" min="1" max="10" value="3" class="align-middle accent-cyan-400" /></label>
              <label><span id="tpFontLbl"></span>: <input type="range" id="tpFont" min="20" max="46" value="30" oninput="updateTpFont(this.value)" class="align-middle accent-cyan-400" /></label>
            </div>
          </div>

          <div class="relative">
            <div class="absolute top-[38%] left-0 right-0 h-11 border-y-2 border-cyan-400/45 bg-cyan-400/5 pointer-events-none z-10"></div>
            <div id="tpViewport" class="h-72 overflow-y-auto px-6 pt-24 pb-40 text-center font-bold leading-relaxed" style="font-size: 30px;">
              <div id="tpContent"></div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- TAB 4: COMPETITOR & PACING AUDIT -->
    <section id="tab-audit" class="tab-panel hidden space-y-6">
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <!-- Quick Pacing Audit -->
        <div class="glass-card rounded-2xl p-5 space-y-4">
          <h3 id="auditQuickTitle" class="text-base font-bold text-white"></h3>
          <div class="grid grid-cols-3 gap-3">
            <div>
              <label id="auditDurLbl" class="block text-xs text-slate-400 mb-1"></label>
              <input type="number" id="myDur" value="25" min="5" max="180" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-sm text-white" />
            </div>
            <div>
              <label id="auditF3Lbl" class="block text-xs text-slate-400 mb-1"></label>
              <input type="number" id="myF3" value="1" min="0" max="15" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-sm text-white" />
            </div>
            <div>
              <label id="auditTotLbl" class="block text-xs text-slate-400 mb-1"></label>
              <input type="number" id="myTot" value="6" min="1" max="120" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-sm text-white" />
            </div>
          </div>
          <div>
            <label id="auditHookLbl" class="block text-xs text-slate-400 mb-1"></label>
            <input type="text" id="myHookInput" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-sm text-white" />
          </div>
          <button onclick="runQuickAudit()" id="auditQuickBtn" class="w-full py-2.5 rounded-xl bg-cyan-400 hover:bg-cyan-300 text-slate-950 font-extrabold text-sm transition"></button>
          <div id="quickAuditResult" class="hidden space-y-3 pt-2"></div>
        </div>

        <!-- Video Upload Vision Audit -->
        <div class="glass-card rounded-2xl p-5 space-y-4">
          <h3 id="auditVideoTitle" class="text-base font-bold text-white"></h3>
          <p id="auditDesc" class="text-xs sm:text-sm text-slate-400"></p>
          <input type="file" id="auditVideoFile" accept="video/mp4,video/quicktime" class="block w-full text-xs text-slate-300 file:me-3 file:py-2 file:px-4 file:rounded-xl file:border-0 file:text-xs file:font-bold file:bg-pink-500/20 file:text-pink-300 hover:file:bg-pink-500/30 cursor-pointer" />
          <button onclick="runVideoAudit()" id="auditVideoBtn" class="w-full py-2.5 rounded-xl bg-gradient-to-r from-pink-500 to-purple-600 hover:opacity-95 text-white font-extrabold text-sm transition"></button>
          <div id="videoAuditStatus" class="hidden text-sm text-pink-300 font-medium"></div>
          <div id="videoAuditOutput" class="hidden markdown-body bg-slate-950/70 border border-slate-800 rounded-xl p-4 text-sm max-h-96 overflow-y-auto"></div>
        </div>
      </div>
    </section>

    <!-- TAB 5: LIVE TREND & COMPETITOR SCANNER -->
    <section id="tab-live" class="tab-panel hidden space-y-6">
      <div class="glass-card rounded-2xl p-5 space-y-4">
        <div>
          <h2 id="liveHeader" class="text-lg font-bold text-white"></h2>
          <p id="liveSub" class="text-xs sm:text-sm text-slate-400 mt-0.5"></p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div>
            <label id="livePlatLbl" class="block text-xs font-bold text-slate-300 mb-1"></label>
            <select id="livePlatform" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2.5 text-sm text-white">
              <option value="tiktok">TikTok</option>
              <option value="instagram">Instagram Reels</option>
            </select>
          </div>
          <div>
            <label id="liveModeLbl" class="block text-xs font-bold text-slate-300 mb-1"></label>
            <select id="liveMode" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2.5 text-sm text-white">
              <option value="hashtag" id="optHashtag"></option>
              <option value="profile" id="optProfile"></option>
            </select>
          </div>
          <div>
            <label id="liveQueryLbl" class="block text-xs font-bold text-slate-300 mb-1"></label>
            <input type="text" id="liveQueryInput" placeholder="#uzay #space #nasa" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2.5 text-sm text-white focus:outline-none focus:border-cyan-400" />
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 items-center">
          <div>
            <label id="liveNicheLbl" class="block text-xs font-bold text-slate-300 mb-1"></label>
            <input type="text" id="liveNicheInput" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-sm text-white" />
          </div>
          <div>
            <label class="block text-xs font-bold text-slate-300 mb-1"><span id="liveLimitLbl"></span>: <span id="liveLimitVal" class="text-cyan-300">4</span></label>
            <input type="range" id="liveLimit" min="2" max="8" value="4" oninput="document.getElementById('liveLimitVal').innerText=this.value" class="w-full accent-cyan-400" />
          </div>
          <label class="inline-flex items-center gap-2 text-xs sm:text-sm text-slate-200 cursor-pointer pt-4">
            <input type="checkbox" id="liveSaveDb" checked class="w-4 h-4 accent-cyan-400" />
            <span id="liveSaveDbLbl"></span>
          </label>
        </div>

        <button onclick="runLiveScan()" id="liveRunBtn" class="w-full py-3 rounded-xl bg-gradient-to-r from-cyan-400 to-emerald-400 hover:opacity-95 text-slate-950 font-extrabold text-sm transition"></button>
        <div id="liveStatusBox" class="hidden rounded-xl p-3.5 text-sm font-medium bg-slate-900 border border-cyan-400/30 text-cyan-200"></div>
      </div>

      <div id="liveResultsGrid" class="grid grid-cols-1 md:grid-cols-2 gap-4"></div>
    </section>

    <!-- TAB 6: HOW IT WORKS / GUIDE -->
    <section id="tab-about" class="tab-panel hidden space-y-6">
      <div class="glass-card rounded-2xl p-6 space-y-3">
        <h2 id="aboutHeroTitle" class="text-xl font-extrabold text-cyan-300"></h2>
        <p id="aboutHeroSub" class="text-sm text-slate-200 leading-relaxed"></p>
      </div>

      <div>
        <h3 id="aboutPipelineHeader" class="text-base font-bold text-white mb-3"></h3>
        <div id="aboutStepsGrid" class="grid grid-cols-1 md:grid-cols-2 gap-4"></div>
      </div>

      <div>
        <h3 id="aboutModulesHeader" class="text-base font-bold text-white mb-3"></h3>
        <div id="aboutModulesList" class="space-y-3"></div>
      </div>

      <div>
        <h3 id="aboutMetricsHeader" class="text-base font-bold text-white mb-3"></h3>
        <div id="aboutMetricsGrid" class="grid grid-cols-1 md:grid-cols-2 gap-4"></div>
      </div>

      <div class="glass-card rounded-2xl p-5">
        <h3 id="aboutTipsHeader" class="text-base font-bold text-amber-300 mb-2.5"></h3>
        <ul id="aboutTipsList" class="space-y-2 text-sm text-slate-200 list-disc ps-5"></ul>
      </div>
    </section>

  </main>

  <script>
    const I18N = {
      tr: {
        dir: "ltr",
        title: "TrendPulse AI — Erken Trend Radarı & Çekim Stüdyosu",
        subtitle: "Doyuma ulaşmamış mikro-trendleri yakala, formatı tek tıkla kendi nişine uyarla ve Teleprompter ile çek",
        platform: "Platform",
        niche: "Niş / Kategori",
        radar_banner: "🔥 BUGÜNÜN ERKEN TREND SİNYALİ",
        hook_win: "En Yüksek Çarpanlı Kanca",
        pace_win: "Kazanan Kurgu Hızı",
        first3_win: "İlk 3 Saniye Hedefi",
        m_videos: "Radardaki Viral",
        m_outlier: "Ort. Patlama Çarpanı",
        m_cuts: "İdeal Sahne Kesmesi",
        m_duration: "İdeal Sahne Süresi",
        tab_radar: "🔥 Erken Trend Radarı",
        tab_swipe: "🗂️ Format Kütüphanesi (Swipe File)",
        tab_studio: "🎬 Çekim Stüdyosu & Teleprompter",
        tab_audit: "⚔️ Rakip & Kurgu Teşhisi",
        tab_live: "🔍 Canlı Trend Ara",
        tab_about: "ℹ️ Nasıl Çalışır?",
        breakout_header: "🚀 Doyuma Ulaşmadan Yakalanan Patlama Formatları",
        breakout_sub: "Takipçi ortalamasının katbekat üzerine çıkan yüksek ivmeli videolar",
        use_studio: "🎬 Stüdyoda Uyarla",
        save_swipe: "⭐ Kaydet",
        saved_swipe: "✅ Kaydedildi",
        only_saved: "⭐ Sadece Kaydettiğim Formatları (Swipe File) Göster",
        swipe_empty: "Henüz Swipe File klasörüne format kaydetmedin. Kartlardaki '⭐ Kaydet' butonunu kullan.",
        studio_loaded: "🎯 Seçili Viral Format Stüdyoya Yüklendi:",
        studio_clear: "Formatı Temizle",
        studio_topic_lbl: "Kendi Video Konunu / Ürününü / Nişini Yaz",
        studio_topic_ph: "Örn: Yapay zeka ile günde 2 saatte içerik üreten freelancer iş modeli",
        studio_dur_lbl: "Hedef Video Süresi",
        studio_btn: "⚡ Viral Senaryo + Teleprompter Metni Üret",
        studio_spin: "Seçili viral formatın kurgu matematiği senin konuna uyarlanıyor...",
        tp_title: "📺 Canlı Tarayıcı Teleprompter (Kameraya Bakarak Oku)",
        tp_play: "▶ Başlat",
        tp_pause: "⏸ Duraklat",
        tp_reset: "↺ Başa Sar",
        tp_mirror: "Ayna Modu",
        tp_speed: "Akış Hızı",
        tp_font: "Yazı Boyutu",
        tp_default: "Buraya üretilen senaryo otomatik gelecek veya kendi metnini doğrudan yapıştırıp kameraya bakarak okuyabilirsin.\n\nİlk 3 saniyede izleyiciyi durduracak sert bir kanca ile başla. Her 2 saniyede bir açı değiştir veya ekrana anahtar kelime yansıt!",
        audit_quick_title: "⚡ Hızlı Rakip & Kurgu Kıyaslama Teşhisi",
        audit_video_title: "🎥 Videomu Yükle (AI Görüntülü Teşhis)",
        audit_dur: "Video Süren (sn)",
        audit_f3: "İlk 3 Sn Kesme",
        audit_tot: "Toplam Kesme",
        audit_hook_lbl: "İlk 3 Saniye Kanca Cümlen (Opsiyonel)",
        audit_quick_btn: "⚔️ Rakiplerle Kıyasla ve Teşhis Koy",
        audit_desc: "Kendi dikey videonu (MP4/MOV) yükle; yapay zeka ilk 3 saniye kancanı, kesme hızını ve nişindeki rakiplere göre eksiklerini puanlasın.",
        audit_video_btn: "🚀 Videomu Rakiplerle Kıyasla",
        audit_spin: "Gemini kurgu yönetmeni videonu izliyor ve rakip verileriyle kıyaslıyor...",
        chart1: "Kurgu Hızı vs. Viralite (Outlier Skoru)",
        chart2: "En Çok Kazandıran Kanca (Hook) Türleri",
        first_3s: "İlk 3 Sn",
        cuts: "Kesme",
        live_header: "🔍 Canlı Niş & Rakip Trend Tarayıcı",
        live_sub: "Tek veya birden fazla hashtag (#uzay #space #nasa) ya da rakip hesap girin; sistem videoları çekip kurgu matematiğini çıkarsın.",
        live_plat: "Platform",
        live_mode: "Arama Türü",
        live_opt_tag: "#️⃣ Hashtag / Niş (Çoklu destekli)",
        live_opt_prof: "👤 Rakip Hesap (@kullanici)",
        live_query: "Aranacak Etiket(ler) veya Kullanıcı Adı",
        live_niche: "Kaydedilecek Kategori Adı",
        live_limit: "Analiz Edilecek Video Sayısı",
        live_save_db: "Sonuçları ana veritabanına (Supabase) kaydet",
        live_btn: "🚀 Canlı Taramayı Başlat",
        live_spin: "📡 Canlı veriler çekiliyor ve Gemini ile saniye saniye kurgu reçetesi çıkarılıyor (30–60 sn)...",
        ai_prompt_lang: "Yanıtı tamamen Türkçe olarak yaz.",
        hooks: {
          shock: "Şok & Ters Köşe",
          curiosity: "Merak & Gizem",
          proof: "Gelir & Somut Kanıt",
          emotion: "Duygusal & İlham",
          challenge: "Sert Gerçek & Meydan Okuma",
          comparison: "Kıyaslama & Liste",
          humor: "Mizah & Skeç",
          general: "Doğrudan Değer & İpucu"
        },
        about: {
          hero_title: "ℹ️ TrendPulse AI Nedir & Nasıl Çalışır?",
          hero_sub: "TrendPulse AI; TikTok ve Instagram Reels üzerindeki viral kısa videoları yalnızca izlenme sayılarına göre listeleyen pasif bir analiz aracı değil, videoların kurgu matematiğini çözüp çekime hazır senaryoya dönüştüren uçtan uca bir içerik üretim stüdyosudur.",
          pipeline_header: "⚙️ Sistem Mimarisi: 4 Adımda Viralite Mühendisliği",
          steps: [
            ["1. Otonom & Canlı Veri Toplama", "Arka planda çalışan zamanlayıcı ve Apify veri motorları her saat belirlenen nişlerden yüksek etkileşimli TikTok ve Reels videolarını toplar. Canlı Trend Ara sekmesinden anlık hashtag veya rakip analizi de başlatabilirsiniz."],
            ["2. Çok Modlu Yapay Zeka Analizi", "Toplanan videoların kapak kareleri, açıklamaları, süreleri ve etkileşim oranları Gemini AI tarafından incelenir. İlk 3 saniyedeki kanca türü, sahne geçiş sıklığı ve kurgu ritmi çıkarılır."],
            ["3. Aykırı Değer (Outlier) Matematiği", "Bir videonun büyük bir hesaptan geldiği için mi yoksa formatı gerçekten güçlü olduğu için mi izlendiğini ayırt etmek amacıyla izlenme sayısı takipçi tabanına oranlanır (Outlier Çarpanı)."],
            ["4. Çekim Stüdyosu & Uygulama", "Beğendiğiniz herhangi bir viral format tek tıkla Çekim Stüdyosuna aktarılır; kendi konunuza uyarlanmış senaryoya dönüşür ve tarayıcı içi teleprompter ile doğrudan kayda hazır hale gelir."]
          ],
          modules_header: "🧭 Stüdyo Modülleri Rehberi",
          modules: [
            ["🔥 Erken Trend Radarı", "Veritabanındaki en yüksek çarpanlı viral videoları listeler. Kategori ve platform filtreleriyle nişinizde yükselen kurgu kalıplarını keşfedebilir, beğendiklerinizi Swipe File'a kaydedebilir veya doğrudan stüdyoya gönderebilirsiniz."],
            ["🗂️ Format Kütüphanesi (Swipe File)", "İleride kullanmak üzere yıldızladığınız başarılı video formatlarının toplandığı kişisel ilham arşivinizi yönetmenizi sağlar."],
            ["🎬 Çekim Stüdyosu & Teleprompter", "Seçilen bir viral videonun saniye saniye kurgu reçetesini kendi nişinize uyarlar. Akış hızı ve yazı boyutu ayarlanabilen kayan ekranlı teleprompter ile çekim yapmanızı kolaylaştırır."],
            ["⚔️ Rakip & Kurgu Teşhisi", "Kendi video sürenizi ve planladığınız sahne kesme sayısını sektördeki viral ortalamalarla kıyaslar veya yüklediğiniz videoyu Gemini ile saniye saniye analiz eder."],
            ["🔍 Canlı Trend Ara", "Tekli veya çoklu hashtag (#uzay #space #nasa) ya da rakip kullanıcı adı girerek Apify üzerinden anlık veri çekmenizi ve sonuçları kalıcı olarak veritabanına eklemenizi sağlar."]
          ],
          metrics_header: "📊 Temel Metrikler Sözlüğü",
          metrics: [
            ["🔥 Outlier Skoru (Viral Çarpan)", "Videonun izlenme sayısının hesabın takipçi sayısına oranıdır. 10x ve üzeri bir çarpan, videonun hesap büyüklüğünden bağımsız olarak kurgu ve kanca gücüyle keşfete düştüğünü gösterir."],
            ["⚡ İlk 3 Saniye Kesmesi", "İzleyicinin videoyu kaydırmadan durmasını sağlayan ilk 3 saniyedeki görsel sahne/açı değişimi sayısıdır. Yüksek tutunma için genellikle 2–3 kesme idealdir."],
            ["⏱️ Ort. Sahne Süresi (Tempo)", "Toplam video süresinin toplam sahne kesme sayısına bölünmesiyle bulunur. Süre ne kadar kısaysa videonun görsel temposu o kadar dinamiktir."],
            ["🪝 Kanca Türü (Hook Type)", "İzleyiciyi ilk saniyede yakalayan psikolojik tetikleyicidir (Örn: Merak ve Şok, Karşılaştırma, Hata Gösterimi, Sonuçtan Başlama)."]
          ],
          tips_header: "💡 Hızlı Kullanım İpuçları",
          tips: [
            "Çoklu Hashtag Araması: Canlı Trend Ara sekmesinde etiketleri #uzay #space #nasa şeklinde yan yana yazarak tek seferde tarayabilirsiniz.",
            "Tek Tıkla Uyarlama: Herhangi bir karttaki Stüdyoda Uyarla butonuna bastığınızda ilgili videonun kurgu matematiği otomatik olarak Çekim Stüdyosu sekmesine yüklenir.",
            "Otomatik Veri Güncelleme: Arka plan işçisi her saat yeni videoları analiz edip veritabanına ekler."
          ]
        }
      },
      en: {
        dir: "ltr",
        title: "TrendPulse AI — Early Trend Radar & Shooting Studio",
        subtitle: "Catch unsaturated micro-trends early, adapt winning formats in one click, and shoot with a live Teleprompter",
        platform: "Platform",
        niche: "Niche / Category",
        radar_banner: "🔥 TODAY'S EARLY TREND SIGNAL",
        hook_win: "Highest Multiplier Hook",
        pace_win: "Winning Editing Pace",
        first3_win: "First 3s Cut Target",
        m_videos: "Virals on Radar",
        m_outlier: "Avg. Breakout Multiplier",
        m_cuts: "Target Scene Cuts",
        m_duration: "Target Scene Pace",
        tab_radar: "🔥 Early Trend Radar",
        tab_swipe: "🗂️ Format Library (Swipe File)",
        tab_studio: "🎬 Shooting Studio & Teleprompter",
        tab_audit: "⚔️ Competitor & Pacing Audit",
        tab_live: "🔍 Live Trend Search",
        tab_about: "ℹ️ How It Works",
        breakout_header: "🚀 Breakout Formats Caught Before Saturation",
        breakout_sub: "High-velocity videos outperforming creator follower averages by multiples",
        use_studio: "🎬 Adapt in Studio",
        save_swipe: "⭐ Save",
        saved_swipe: "✅ Saved",
        only_saved: "⭐ Show Only My Saved Formats (Swipe File)",
        swipe_empty: "Your Swipe File is empty. Click '⭐ Save' on any format card to build your collection.",
        studio_loaded: "🎯 Viral Format Loaded into Studio:",
        studio_clear: "Clear Format",
        studio_topic_lbl: "Enter Your Video Topic / Product / Niche",
        studio_topic_ph: "E.g., How freelancers use AI tools to produce client videos in 2 hours a day",
        studio_dur_lbl: "Target Video Length",
        studio_btn: "⚡ Generate Viral Script + Teleprompter",
        studio_spin: "Adapting the selected viral blueprint to your topic...",
        tp_title: "📺 Live Browser Teleprompter (Read While Looking at Camera)",
        tp_play: "▶ Start",
        tp_pause: "⏸ Pause",
        tp_reset: "↺ Reset",
        tp_mirror: "Mirror Mode",
        tp_speed: "Scroll Speed",
        tp_font: "Font Size",
        tp_default: "Your generated script will appear here automatically, or paste any script directly to read smoothly while recording.\n\nOpen with a pattern-interrupt hook in the first 3 seconds. Cut or punch-in every 2 seconds to lock retention!",
        audit_quick_title: "⚡ Instant Competitor & Pacing Diagnostic",
        audit_video_title: "🎥 Upload My Video (AI Vision Audit)",
        audit_dur: "Video Duration (sec)",
        audit_f3: "First 3s Cuts",
        audit_tot: "Total Cuts",
        audit_hook_lbl: "Your First 3s Hook Line (Optional)",
        audit_quick_btn: "⚔️ Benchmark Against Niche Competitors",
        audit_desc: "Upload your vertical video (MP4/MOV); AI will benchmark your first 3-second hook and pacing against top niche competitors.",
        audit_video_btn: "🚀 Benchmark My Video Now",
        audit_spin: "Watching your video and benchmarking against niche competitors...",
        chart1: "Editing Speed vs. Virality (Outlier Score)",
        chart2: "Top Performing Hook Types",
        first_3s: "First 3s",
        cuts: "Cuts",
        live_header: "🔍 Live Niche & Competitor Scanner",
        live_sub: "Enter single or multiple hashtags (#space #nasa) or competitor handles to extract second-by-second editing blueprints.",
        live_plat: "Platform",
        live_mode: "Search Type",
        live_opt_tag: "#️⃣ Hashtag / Niche (Multi-tag supported)",
        live_opt_prof: "👤 Competitor Account (@handle)",
        live_query: "Target Hashtag(s) or Username",
        live_niche: "Category Label to Save",
        live_limit: "Videos to Analyze",
        live_save_db: "Save results to main database (Supabase)",
        live_btn: "🚀 Start Live Scan",
        live_spin: "📡 Fetching live videos and extracting second-by-second editing blueprints with Gemini (30–60s)...",
        ai_prompt_lang: "Write the entire response in English.",
        hooks: {
          shock: "Shock & Plot Twist",
          curiosity: "Curiosity & Mystery",
          proof: "Income & Proof",
          emotion: "Emotional & Story",
          challenge: "Harsh Truth & Challenge",
          comparison: "Comparison & List",
          humor: "Humor & Skit",
          general: "Direct Value & Tip"
        },
        about: {
          hero_title: "ℹ️ What is TrendPulse AI & How It Works",
          hero_sub: "TrendPulse AI is an end-to-end short-form video production studio that reverse-engineers viral TikTok and Instagram Reels editing math into ready-to-shoot scripts.",
          pipeline_header: "⚙️ System Architecture: 4-Step Virality Engine",
          steps: [
            ["1. Autonomous & Live Data Harvesting", "An automated background worker and Apify scrapers collect high-performing TikTok and Reels videos hourly, plus on-demand scans anytime."],
            ["2. Multimodal AI Blueprint Extraction", "Gemini AI analyzes cover frames, captions, pacing, and engagement metrics to extract the first-3-second hook type and montage structure."],
            ["3. Outlier Multiplier Math", "Views are benchmarked against creator follower counts to separate true format-driven virality from large-account reach."],
            ["4. Studio Adaptation & Teleprompter", "Any viral blueprint can be sent to the Shooting Studio in one click, adapted to your topic, and recorded using the built-in browser teleprompter."]
          ],
          modules_header: "🧭 Studio Modules Guide",
          modules: [
            ["🔥 Early Trend Radar", "Discover top-performing viral formats filtered by platform and niche."],
            ["🗂️ Format Library (Swipe File)", "Save and organize your favorite winning video blueprints for future shoots."],
            ["🎬 Shooting Studio & Teleprompter", "Rewrite viral structures for your own niche and record with adjustable teleprompter scrolling."],
            ["⚔️ Competitor & Editing Audit", "Benchmark your planned video duration and cut count against viral niche averages, or upload an MP4/MOV for frame-level AI critique."],
            ["🔍 Live Trend Search", "Run real-time multi-hashtag or competitor handle scans and save new insights directly to the database."]
          ],
          metrics_header: "📊 Key Metrics Glossary",
          metrics: [
            ["🔥 Outlier Score", "Ratio of video views to account followers. Scores above 10x indicate strong format-driven reach."],
            ["⚡ First 3s Cuts", "Number of visual scene changes in the opening 3 seconds to stop viewer scroll."],
            ["⏱️ Avg. Scene Duration", "Total duration divided by total cuts—measures overall editing speed and pacing."],
            ["🪝 Hook Type", "The psychological trigger used in the opening seconds (e.g., Curiosity & Shock, Bold Claim, Visual Contrast)."]
          ],
          tips_header: "💡 Quick Usage Tips",
          tips: [
            "Multi-Hashtag Scans: Enter multiple tags like #space #nasa #science together in Live Trend Search.",
            "One-Click Adaptation: Click Adapt in Studio on any card to load its pacing blueprint directly into the teleprompter.",
            "Continuous Updates: New viral entries are ingested automatically every hour."
          ]
        }
      },
      ar: {
        dir: "rtl",
        title: "TrendPulse AI — رادار الترند المبكر واستوديو التصوير",
        subtitle: "اكتشف الترندات الصاعدة قبل تشبعها، خصص القالب بنقرة واحدة، وصوّر باستخدام الملقن المباشر",
        platform: "المنصة",
        niche: "المجال / الفئة",
        radar_banner: "🔥 إشارة الترند المبكر اليوم",
        hook_win: "أقوى نوع خطاف",
        pace_win: "سرعة المونتاج الفائزة",
        first3_win: "هدف أول 3 ثوانٍ",
        m_videos: "فيديوهات الرادار",
        m_outlier: "متوسط مضاعف الانتشار",
        m_cuts: "القطعات المثالية",
        m_duration: "مدة المشهد المثالية",
        tab_radar: "🔥 رادار الترند المبكر",
        tab_swipe: "🗂️ مكتبة القوالب (Swipe File)",
        tab_studio: "🎬 استوديو التصوير والملقن",
        tab_audit: "⚔️ تشخيص المنافسين والمونتاج",
        tab_live: "🔍 بحث الترند المباشر",
        tab_about: "ℹ️ كيف يعمل؟",
        breakout_header: "🚀 قوالب صاعدة تم رصدها قبل التشبع",
        breakout_sub: "فيديوهات حققت أضعاف متوسط مشاهدات الحساب في وقت قياسي",
        use_studio: "🎬 خصص في الاستوديو",
        save_swipe: "⭐ حفظ",
        saved_swipe: "✅ محفوظ",
        only_saved: "⭐ عرض القوالب المحفوظة فقط (Swipe File)",
        swipe_empty: "مجلد الحفظ فارغ. اضغط على '⭐ حفظ' في أي بطاقة لإضافتها هنا.",
        studio_loaded: "🎯 تم تحميل القالب الفيروسي في الاستوديو:",
        studio_clear: "مسح القالب",
        studio_topic_lbl: "اكتب موضوع الفيديو أو منتجك",
        studio_topic_ph: "مثال: كيف تستخدم أدوات الذكاء الاصطناعي لصناعة المحتوى في ساعتين يومياً",
        studio_dur_lbl: "مدة الفيديو المستهدفة",
        studio_btn: "⚡ إنشاء السيناريو + نص الملقن",
        studio_spin: "جاري تكييف القالب الفيروسي مع موضوعك...",
        tp_title: "📺 الملقن النصي المباشر (اقرأ أثناء النظر للكاميرا)",
        tp_play: "▶ ابدأ",
        tp_pause: "⏸ إيقاف مؤقت",
        tp_reset: "↺ إعادة",
        tp_mirror: "وضع المرآة",
        tp_speed: "سرعة التمرير",
        tp_font: "حجم الخط",
        tp_default: "سيظهر السيناريو هنا تلقائياً، أو الصق نصك مباشرة للقراءة بسلاسة أثناء التصوير.\n\nابدأ بخطاف قوي في أول 3 ثوانٍ، وغيّر زاوية المشهد كل ثانيتين!",
        audit_quick_title: "⚡ تشخيص سريع ومقارنة بالمنافسين",
        audit_video_title: "🎥 ارفع الفيديو (تحليل بصري بالذكاء الاصطناعي)",
        audit_dur: "مدة الفيديو (ثانية)",
        audit_f3: "قطعات أول 3 ثوانٍ",
        audit_tot: "إجمالي القطعات",
        audit_hook_lbl: "جملة الخطاف في أول 3 ثوانٍ (اختياري)",
        audit_quick_btn: "⚔️ قارن مع المنافسين وشخّص الأداء",
        audit_desc: "ارفع الفيديو الخاص بك (MP4/MOV) ليقوم الذكاء الاصطناعي بمقارنة خطافك وسرعة مونتاجك مع المنافسين.",
        audit_video_btn: "🚀 قارن الفيديو الآن",
        audit_spin: "جاري مشاهدة الفيديو ومقارنته مع بيانات المنافسين...",
        chart1: "سرعة المونتاج مقابل الانتشار",
        chart2: "أكثر أنواع الخطافات (Hook) نجاحاً",
        first_3s: "أول 3 ثوانٍ",
        cuts: "قطعة",
        live_header: "🔍 ماسح الترند والمنافسين المباشر",
        live_sub: "أدخل هاشتاغ واحد أو عدة هاشتاغات أو اسم حساب منافس لاستخراج مخطط المونتاج فوراً.",
        live_plat: "المنصة",
        live_mode: "نوع البحث",
        live_opt_tag: "#️⃣ هاشتاغ / مجال",
        live_opt_prof: "👤 حساب منافس",
        live_query: "الهاشتاغ أو اسم المستخدم",
        live_niche: "اسم الفئة للحفظ",
        live_limit: "عدد الفيديوهات للتحليل",
        live_save_db: "حفظ النتائج في قاعدة البيانات الرئيسية",
        live_btn: "🚀 بدء الفحص المباشر",
        live_spin: "📡 جاري سحب الفيديوهات وتحليل المونتاج عبر الذكاء الاصطناعي (30–60 ثانية)...",
        ai_prompt_lang: "اكتب الإجابة بالكامل باللغة العربية الفصحى.",
        hooks: {
          shock: "صدمة ومفاجأة",
          curiosity: "الفضول والغموض",
          proof: "إثبات الدخل والنتائج",
          emotion: "عاطفي وإلهام",
          challenge: "حقيقة صادمة وتحدي",
          comparison: "مقارنة وقائمة",
          humor: "فكاهة وتمثيل",
          general: "قيمة مباشرة ونصيحة"
        },
        about: {
          hero_title: "ℹ️ ما هو TrendPulse AI وكيف يعمل؟",
          hero_sub: "TrendPulse AI هو استوديو متكامل لإنتاج الفيديوهات القصيرة يقوم بتحليل رياضيات المونتاج للفيديوهات الفيروسية وتحويلها إلى نصوص جاهزة للتصوير.",
          pipeline_header: "⚙️ آلية العمل في 4 خطوات",
          steps: [
            ["1. جمع البيانات التلقائي والمباشر", "يقوم النظام بسحب أحدث الفيديوهات الرائجة كل ساعة عبر Apify، مع إمكانية البحث الفوري بالهاشتاغ أو اسم المنافس."],
            ["2. تحليل الذكاء الاصطناعي للمونتاج", "يحلل Gemini AI الصور المصغرة والنصوص والإيقاع لاستخراج خطاف الثواني الثلاث الأولى ومخطط المونتاج."],
            ["3. معادلة المضاعف (Outlier Score)", "مقارنة المشاهدات بعدد المتابعين لاكتشاف الفيديوهات التي نجحت بفضل قوة الفكرة والمونتاج."],
            ["4. استوديو التصوير والتلقين", "تحويل أي قالب ناجح إلى سيناريو مخصص لمجالك مع شاشة تلقين (Teleprompter) مدمجة."]
          ],
          modules_header: "🧭 دليل أقسام المنصة",
          modules: [
            ["🔥 رادار الترند المبكر", "استكشاف أقوى الفيديوهات الفيروسية حسب المنصة والمجال."],
            ["🗂️ مكتبة القوالب (Swipe File)", "حفظ القوالب المفضلة للرجوع إليها أثناء التصوير."],
            ["🎬 استوديو التصوير والتلقين", "تخصيص السيناريو والتلقين باستخدام شاشة التلقين الذكية."],
            ["⚔️ فحص المنافسين والمونتاج", "مقارنة سرعة مونتاج فيديوهاتك بمتوسط الفيديوهات الناجحة."],
            ["🔍 البحث المباشر", "فحص هاشتاغات متعددة أو حسابات منافسين بشكل فوري."]
          ],
          metrics_header: "📊 قاموس المؤشرات الأساسية",
          metrics: [
            ["🔥 مضاعف الانتشار (Outlier)", "نسبة المشاهدات إلى عدد المتابعين؛ كلما ارتفعت دلّت على قوة الفورمات."],
            ["⚡ قطوع أول 3 ثوانٍ", "عدد تغييرات المشهد في أول 3 ثوانٍ لجذب انتباه المشاهد."],
            ["⏱️ متوسط مدة المشهد", "إجمالي مدة الفيديو مقسوماً على عدد القطوع لقياس سرعة الإيقاع."],
            ["🪝 نوع الخطاف (Hook)", "الأسلوب النفسي المستخدم في بداية الفيديو لمنع التمرير."]
          ],
          tips_header: "💡 نصائح سريعة",
          tips: [
            "البحث المتعدد: يمكنك إدخال عدة هاشتاغات معاً في البحث المباشر.",
            "التخصيص الفوري: استخدم زر التخصيص لنقل أي قالب مباشرة إلى الاستوديو."
          ]
        }
      },
      hi: {
        dir: "ltr",
        title: "TrendPulse AI — अर्ली ट्रेंड रडार और शूटिंग स्टूडियो",
        subtitle: "सैचुरेशन से पहले उभरते माइक्रो-ट्रेंड पकड़ें, एक क्लिक में स्क्रिप्ट बनाएं और टेलीप्रॉम्प्टर से शूट करें",
        platform: "प्लेटफ़ॉर्म",
        niche: "श्रेणी / निश",
        radar_banner: "🔥 आज का अर्ली ट्रेंड सिग्नल",
        hook_win: "सबसे सफल हुक प्रकार",
        pace_win: "विजेता एडिटिंग गति",
        first3_win: "पहले 3 सेकंड का लक्ष्य",
        m_videos: "रडार पर वायरल",
        m_outlier: "औसत ब्रेकआउट गुणांक",
        m_cuts: "आदर्श सीन कट्स",
        m_duration: "आदर्श सीन गति",
        tab_radar: "🔥 अर्ली ट्रेंड रडार",
        tab_swipe: "🗂️ फ़ॉर्मेट लाइब्रेरी (Swipe File)",
        tab_studio: "🎬 शूटिंग स्टूडियो और टेलीप्रॉम्प्टर",
        tab_audit: "⚔️ प्रतिद्वंद्वी और एडिटिंग जांच",
        tab_live: "🔍 लाइव ट्रेंड खोजें",
        tab_about: "ℹ️ यह कैसे काम करता है?",
        breakout_header: "🚀 सैचुरेशन से पहले पकड़े गए ब्रेकआउट फ़ॉर्मेट",
        breakout_sub: "छोटे अकाउंट्स पर कई गुना अधिक व्यूज़ लाने वाले तेज़ ट्रेंड",
        use_studio: "🎬 स्टूडियो में बदलें",
        save_swipe: "⭐ सेव करें",
        saved_swipe: "✅ सेव हो गया",
        only_saved: "⭐ केवल मेरे सेव किए गए फ़ॉर्मेट (Swipe File) दिखाएं",
        swipe_empty: "आपकी Swipe File खाली है। किसी भी कार्ड पर '⭐ सेव करें' दबाएं।",
        studio_loaded: "🎯 वायरल फ़ॉर्मेट स्टूडियो में लोड हो गया:",
        studio_clear: "फ़ॉर्मेट हटाएं",
        studio_topic_lbl: "अपना वीडियो विषय / प्रोडक्ट / निश लिखें",
        studio_topic_ph: "उदाहरण: AI टूल्स से रोज़ 2 घंटे में क्लाइंट वीडियो कैसे बनाएं",
        studio_dur_lbl: "लक्षित वीडियो अवधि",
        studio_btn: "⚡ वायरल स्क्रिप्ट + टेलीप्रॉम्प्टर बनाएं",
        studio_spin: "चुने गए वायरल फ़ॉर्मेट को आपके विषय के अनुसार ढाला जा रहा है...",
        tp_title: "📺 लाइव ब्राउज़र टेलीप्रॉम्प्टर (कैमरे में देखकर पढ़ें)",
        tp_play: "▶ शुरू करें",
        tp_pause: "⏸ रोकें",
        tp_reset: "↺ रीसेट",
        tp_mirror: "मिरर मोड",
        tp_speed: "स्क्रॉल गति",
        tp_font: "फ़ॉन्ट आकार",
        tp_default: "आपकी स्क्रिप्ट यहाँ अपने आप आ जाएगी, या रिकॉर्डिंग करते समय पढ़ने के लिए सीधे यहाँ पेस्ट करें।\n\nपहले 3 सेकंड में दमदार हुक से शुरुआत करें और हर 2 सेकंड में सीन बदलें!",
        audit_quick_title: "⚡ त्वरित प्रतिद्वंद्वी और एडिटिंग तुलना",
        audit_video_title: "🎥 मेरा वीडियो अपलोड करें (AI विज़न जांच)",
        audit_dur: "अवधि (सेकंड)",
        audit_f3: "पहले 3 सेकंड कट्स",
        audit_tot: "कुल सीन कट्स",
        audit_hook_lbl: "पहले 3 सेकंड की हुक लाइन (वैकल्पिक)",
        audit_quick_btn: "⚔️ प्रतिद्वंद्वियों से तुलना करें",
        audit_desc: "अपना वीडियो (MP4/MOV) अपलोड करें; AI आपके हुक और एडिटिंग स्पीड की तुलना शीर्ष प्रतिद्वंद्वियों से करेगा।",
        audit_video_btn: "🚀 अभी तुलना करें",
        audit_spin: "वीडियो देखा जा रहा है और प्रतिद्वंद्वी डेटा से तुलना हो रही है...",
        chart1: "एडिटिंग स्पीड बनाम वायरलिटी",
        chart2: "सबसे सफल हुक (Hook) प्रकार",
        first_3s: "पहले 3 सेकंड",
        cuts: "कट्स",
        live_header: "🔍 लाइव निश और प्रतिद्वंद्वी स्कैनर",
        live_sub: "एक या एक से अधिक हैशटैग या प्रतिद्वंद्वी अकाउंट दर्ज करें और तुरंत एडिटिंग ब्लूप्रिंट निकालें।",
        live_plat: "प्लेटफ़ॉर्म",
        live_mode: "खोज प्रकार",
        live_opt_tag: "#️⃣ हैशटैग / निश",
        live_opt_prof: "👤 प्रतिद्वंद्वी अकाउंट",
        live_query: "हैशटैग या यूज़रनेम",
        live_niche: "सेव करने के लिए श्रेणी का नाम",
        live_limit: "विश्लेषण के लिए वीडियो संख्या",
        live_save_db: "परिणाम मुख्य डेटाबेस में सेव करें",
        live_btn: "🚀 लाइव स्कैन शुरू करें",
        live_spin: "📡 लाइव वीडियो निकाले जा रहे हैं और Gemini से विश्लेषण हो रहा है (30–60 सेकंड)...",
        ai_prompt_lang: "पूरा उत्तर स्पष्ट और सरल हिंदी में लिखें।",
        hooks: {
          shock: "शॉक और ट्विस्ट",
          curiosity: "जिज्ञासा और रहस्य",
          proof: "आय और ठोस प्रमाण",
          emotion: "भावनात्मक कहानी",
          challenge: "कड़वा सच और चुनौती",
          comparison: "तुलना और सूची",
          humor: "हास्य और स्किट",
          general: "सीधा मूल्य और टिप"
        },
        about: {
          hero_title: "ℹ️ TrendPulse AI क्या है और यह कैसे काम करता है?",
          hero_sub: "TrendPulse AI एक एंड-टू-एंड शॉर्ट-फॉर्म वीडियो प्रोडक्शन स्टूडियो है जो वायरल TikTok और Instagram Reels की एडिटिंग गणित को समझकर उन्हें शूट करने के लिए तैयार स्क्रिप्ट में बदलता है।",
          pipeline_header: "⚙️ सिस्टम आर्किटेक्चर: 4-स्टेप वायरल इंजन",
          steps: [
            ["1. ऑटोमेटिक और लाइव डेटा कलेक्शन", "बैकग्राउंड वर्कर और Apify हर घंटे ट्रेंडिंग वीडियो इकट्ठा करते हैं, और आप लाइव स्कैनर से तुरंत सर्च भी कर सकते हैं।"],
            ["2. मल्टीमॉडल AI एडिटिंग विश्लेषण", "Gemini AI थंबनेल, कैप्शन और पेसिंग का विश्लेषण करके पहले 3 सेकंड का हुक और सेकंड-दर-सेकंड एडिटिंग ब्लूप्रिंट निकालता है।"],
            ["3. आउटलायर मल्टीप्लायर गणित", "व्यूज़ की तुलना फॉलोअर्स से करके असली फॉर्मेट-आधारित वायरल वीडियो की पहचान की जाती है।"],
            ["4. शूटिंग स्टूडियो और टेलीप्रॉम्प्टर", "किसी भी वायरल फॉर्मेट को एक क्लिक में अपने विषय के अनुसार बदलें और इन-बिल्ट टेलीप्रॉम्प्टर से रिकॉर्ड करें।"]
          ],
          modules_header: "🧭 स्टूडियो मॉड्यूल गाइड",
          modules: [
            ["🔥 अर्ली ट्रेंड रडार", "प्लेटफ़ॉर्म और निश के अनुसार शीर्ष वायरल फॉर्मेट खोजें।"],
            ["🗂️ फॉर्मेट लाइब्रेरी (Swipe File)", "भविष्य की शूटिंग के लिए अपने पसंदीदा ब्लूप्रिंट सेव करें।"],
            ["🎬 शूटिंग स्टूडियो और टेलीप्रॉम्प्टर", "वायरल स्क्रिप्ट को अपने विषय में बदलें और एडजस्टेबल स्पीड टेलीप्रॉम्प्टर से शूट करें।"],
            ["⚔️ प्रतिद्वंद्वी और एडिटिंग ऑडिट", "अपने वीडियो की अवधि और कट्स की तुलना वायरल औसत से करें।"],
            ["🔍 लाइव ट्रेंड सर्च", "एक साथ कई हैशटैग या प्रतिद्वंद्वी अकाउंट स्कैन करें।"]
          ],
          metrics_header: "📊 मुख्य मेट्रिक्स शब्दकोश",
          metrics: [
            ["🔥 आउटलायर स्कोर", "वीडियो व्यूज़ और फॉलोअर्स का अनुपात। 10x+ स्कोर मजबूत वायरल फॉर्मेट दर्शाता है।"],
            ["⚡ पहले 3 सेकंड के कट्स", "दर्शकों को रोकने के लिए शुरुआती 3 सेकंड में दृश्य बदलावों की संख्या।"],
            ["⏱️ औसत सीन अवधि", "कुल अवधि को कुल कट्स से विभाजित करने पर प्राप्त एडिटिंग गति।"],
            ["🪝 हुक प्रकार", "शुरुआती सेकंड में इस्तेमाल किया गया मनोवैज्ञानिक ट्रिगर।"]
          ],
          tips_header: "💡 त्वरित उपयोग सुझाव",
          tips: [
            "मल्टी-हैशटैग सर्च: लाइव सर्च में #space #nasa जैसे कई टैग एक साथ दर्ज करें।",
            "वन-क्लिक एडैप्टेशन: किसी भी कार्ड पर स्टूडियो बटन दबाकर ब्लूप्रिंट को सीधे टेलीप्रॉम्प्टर में भेजें।"
          ]
        }
      }
    };

    let currentLang = localStorage.getItem("tp_lang") || "tr";
    let allVideos = [];
    let selectedPlatforms = new Set();
    let selectedNiches = new Set();
    let swipeFile = JSON.parse(localStorage.getItem("tp_swipe_file") || "{}");
    let studioTemplate = null;
    let paceChartInst = null;
    let hooksChartInst = null;
    let tpPlaying = false;
    let tpTimer = null;
    let currentBench = { hook: "-", pace: 2.5, first3: 2.0 };

    function escapeHtml(str) {
      return String(str || "")
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;");
    }

    function classifyHook(rawHook) {
      const h = String(rawHook || "").toLowerCase();
      if (["şok", "ters köşe", "absürt", "tezat", "shock", "twist"].some(k => h.includes(k))) return "shock";
      if (["merak", "gizem", "sır", "curiosity", "mystery"].some(k => h.includes(k))) return "curiosity";
      if (["gelir", "finans", "kanıt", "vaad", "tasarruf", "fırsat", "para", "income", "proof"].some(k => h.includes(k))) return "proof";
      if (["duygusal", "yüzleşme", "başarı", "ilham", "umut", "hikaye", "emotion", "story"].some(k => h.includes(k))) return "emotion";
      if (["sert", "meydan", "kışkırtıcı", "emir", "çatışma", "hata", "challenge", "truth"].some(k => h.includes(k))) return "challenge";
      if (["kıyas", "sıralama", "liste", "karşılaştır", "compar", "list"].some(k => h.includes(k))) return "comparison";
      if (["mizah", "şaka", "komik", "skeç", "humor", "funny"].some(k => h.includes(k))) return "humor";
      return "general";
    }

    function getLocalizedHook(rawHook) {
      const key = classifyHook(rawHook);
      return I18N[currentLang].hooks[key] || I18N.en.hooks[key];
    }

    function videoKey(v) {
      return `${v.platform}_${String(v.video_title || "").slice(0, 40)}`;
    }

    function changeLanguage(lang) {
      currentLang = lang;
      localStorage.setItem("tp_lang", lang);
      applyTranslations();
      renderDashboard();
    }

    function applyTranslations() {
      const t = I18N[currentLang];
      document.documentElement.lang = currentLang;
      document.documentElement.dir = t.dir;
      document.getElementById("langSelect").value = currentLang;

      document.getElementById("uiTitle").innerText = t.title;
      document.getElementById("uiSubtitle").innerText = t.subtitle;
      document.getElementById("lblPlatform").innerText = t.platform + ":";
      document.getElementById("lblNiche").innerText = t.niche + ":";

      document.getElementById("radarBannerTitle").innerText = t.radar_banner;
      document.getElementById("lblHookWin").innerText = t.hook_win;
      document.getElementById("lblPaceWin").innerText = t.pace_win;
      document.getElementById("lblFirst3Win").innerText = t.first3_win;

      document.getElementById("kpiLabelVideos").innerText = t.m_videos;
      document.getElementById("kpiLabelOutlier").innerText = t.m_outlier;
      document.getElementById("kpiLabelCuts").innerText = t.m_cuts;
      document.getElementById("kpiLabelDuration").innerText = t.m_duration;

      document.getElementById("tabBtn-radar").innerText = t.tab_radar;
      document.getElementById("tabBtn-swipe").innerText = t.tab_swipe;
      document.getElementById("tabBtn-studio").innerText = t.tab_studio;
      document.getElementById("tabBtn-audit").innerText = t.tab_audit;
      document.getElementById("tabBtn-live").innerText = t.tab_live;
      document.getElementById("tabBtn-about").innerText = t.tab_about;

      document.getElementById("breakoutHeader").innerText = t.breakout_header;
      document.getElementById("breakoutSub").innerText = t.breakout_sub;
      document.getElementById("chart1Title").innerText = t.chart1;
      document.getElementById("chart2Title").innerText = t.chart2;

      document.getElementById("lblOnlySaved").innerText = t.only_saved;
      document.getElementById("swipeEmptyMsg").innerText = t.swipe_empty;

      document.getElementById("studioClearBtn").innerText = t.studio_clear;
      document.getElementById("studioTopicLbl").innerText = t.studio_topic_lbl;
      document.getElementById("studioTopicInput").placeholder = t.studio_topic_ph;
      document.getElementById("studioDurLbl").innerText = t.studio_dur_lbl;
      document.getElementById("studioGenBtn").innerText = t.studio_btn;

      document.getElementById("tpTitle").innerText = t.tp_title;
      document.getElementById("tpPlayBtn").innerText = tpPlaying ? t.tp_pause : t.tp_play;
      document.getElementById("tpResetBtn").innerText = t.tp_reset;
      document.getElementById("tpMirrorLbl").innerText = t.tp_mirror;
      document.getElementById("tpSpeedLbl").innerText = t.tp_speed;
      document.getElementById("tpFontLbl").innerText = t.tp_font;
      if (!document.getElementById("tpEditor").dataset.customized) {
        document.getElementById("tpEditor").value = t.tp_default;
        syncTeleprompterText();
      }

      document.getElementById("auditQuickTitle").innerText = t.audit_quick_title;
      document.getElementById("auditVideoTitle").innerText = t.audit_video_title;
      document.getElementById("auditDurLbl").innerText = t.audit_dur;
      document.getElementById("auditF3Lbl").innerText = t.audit_f3;
      document.getElementById("auditTotLbl").innerText = t.audit_tot;
      document.getElementById("auditHookLbl").innerText = t.audit_hook_lbl;
      document.getElementById("auditQuickBtn").innerText = t.audit_quick_btn;
      document.getElementById("auditDesc").innerText = t.audit_desc;
      document.getElementById("auditVideoBtn").innerText = t.audit_video_btn;

      document.getElementById("liveHeader").innerText = t.live_header;
      document.getElementById("liveSub").innerText = t.live_sub;
      document.getElementById("livePlatLbl").innerText = t.live_plat;
      document.getElementById("liveModeLbl").innerText = t.live_mode;
      document.getElementById("optHashtag").innerText = t.live_opt_tag;
      document.getElementById("optProfile").innerText = t.live_opt_prof;
      document.getElementById("liveQueryLbl").innerText = t.live_query;
      document.getElementById("liveNicheLbl").innerText = t.live_niche;
      document.getElementById("liveLimitLbl").innerText = t.live_limit;
      document.getElementById("liveSaveDbLbl").innerText = t.live_save_db;
      document.getElementById("liveRunBtn").innerText = t.live_btn;

      // About Tab
      const ab = t.about;
      document.getElementById("aboutHeroTitle").innerText = ab.hero_title;
      document.getElementById("aboutHeroSub").innerText = ab.hero_sub;
      document.getElementById("aboutPipelineHeader").innerText = ab.pipeline_header;
      document.getElementById("aboutStepsGrid").innerHTML = ab.steps.map(s => `
        <div class="glass-card rounded-2xl p-4">
          <div class="font-bold text-white text-sm mb-1">${escapeHtml(s[0])}</div>
          <p class="text-xs text-slate-400 leading-relaxed">${escapeHtml(s[1])}</p>
        </div>
      `).join("");

      document.getElementById("aboutModulesHeader").innerText = ab.modules_header;
      document.getElementById("aboutModulesList").innerHTML = ab.modules.map(m => `
        <div class="glass-card rounded-2xl p-4">
          <div class="font-bold text-cyan-300 text-sm mb-1">${escapeHtml(m[0])}</div>
          <p class="text-xs sm:text-sm text-slate-300">${escapeHtml(m[1])}</p>
        </div>
      `).join("");

      document.getElementById("aboutMetricsHeader").innerText = ab.metrics_header;
      document.getElementById("aboutMetricsGrid").innerHTML = ab.metrics.map(mt => `
        <div class="glass-card rounded-2xl p-4">
          <div class="font-bold text-amber-300 text-sm mb-1">${escapeHtml(mt[0])}</div>
          <p class="text-xs text-slate-400 leading-relaxed">${escapeHtml(mt[1])}</p>
        </div>
      `).join("");

      document.getElementById("aboutTipsHeader").innerText = ab.tips_header;
      document.getElementById("aboutTipsList").innerHTML = ab.tips.map(tp => `<li>${escapeHtml(tp)}</li>`).join("");
    }

    function switchTab(tabId) {
      document.querySelectorAll(".tab-panel").forEach(el => el.classList.add("hidden"));
      document.querySelectorAll(".tab-btn").forEach(btn => {
        btn.classList.remove("active");
        btn.classList.add("text-slate-300");
      });
      document.getElementById(`tab-${tabId}`).classList.remove("hidden");
      const activeBtn = document.getElementById(`tabBtn-${tabId}`);
      activeBtn.classList.add("active");
      activeBtn.classList.remove("text-slate-300");
    }

    async function fetchData(resetFilters = false) {
      try {
        const res = await fetch("/api/data");
        const data = await res.json();
        allVideos = data.videos || [];
        const plats = [...new Set(allVideos.map(v => v.platform).filter(Boolean))];
        const niches = [...new Set(allVideos.map(v => v.niche).filter(Boolean))];

        if (resetFilters || selectedPlatforms.size === 0) selectedPlatforms = new Set(plats);
        if (resetFilters || selectedNiches.size === 0) selectedNiches = new Set(niches);

        renderFilterPills(plats, niches);
        renderDashboard();
      } catch (err) {
        console.error(err);
      }
    }

    function renderFilterPills(plats, niches) {
      document.getElementById("platformFilters").innerHTML = plats.map(p => {
        const active = selectedPlatforms.has(p);
        return `<button onclick="toggleFilter('platform', '${escapeHtml(p)}')" class="px-3 py-1 rounded-full text-xs font-bold border transition ${active ? 'bg-cyan-400/20 border-cyan-400 text-cyan-300' : 'bg-slate-900 border-slate-700 text-slate-400'}">${escapeHtml(p.toUpperCase())}</button>`;
      }).join("");

      document.getElementById("nicheFilters").innerHTML = niches.map(n => {
        const active = selectedNiches.has(n);
        return `<button onclick="toggleFilter('niche', '${escapeHtml(n)}')" class="px-2.5 py-1 rounded-full text-xs font-semibold border transition ${active ? 'bg-pink-500/20 border-pink-400 text-pink-300' : 'bg-slate-900 border-slate-700 text-slate-400'}">${escapeHtml(n)}</button>`;
      }).join("");
    }

    function toggleFilter(type, val) {
      const targetSet = type === "platform" ? selectedPlatforms : selectedNiches;
      if (targetSet.has(val)) {
        if (targetSet.size > 1) targetSet.delete(val);
      } else {
        targetSet.add(val);
      }
      const plats = [...new Set(allVideos.map(v => v.platform).filter(Boolean))];
      const niches = [...new Set(allVideos.map(v => v.niche).filter(Boolean))];
      renderFilterPills(plats, niches);
      renderDashboard();
    }

    function getFilteredVideos() {
      return allVideos.filter(v => selectedPlatforms.has(v.platform) && selectedNiches.has(v.niche));
    }

    function renderDashboard() {
      const t = I18N[currentLang];
      const filtered = getFilteredVideos();
      if (!filtered.length) return;

      const sortedByOutlier = [...filtered].sort((a, b) => (b.outlier_score || 0) - (a.outlier_score || 0));
      const topQ = sortedByOutlier.slice(0, Math.max(3, Math.floor(sortedByOutlier.length / 3)));

      const hookScores = {};
      filtered.forEach(v => {
        const lh = getLocalizedHook(v.hook_type);
        if (!hookScores[lh]) hookScores[lh] = { sum: 0, count: 0 };
        hookScores[lh].sum += Number(v.outlier_score || 0);
        hookScores[lh].count += 1;
      });
      const winningHook = Object.entries(hookScores)
        .map(([k, obj]) => [k, obj.sum / obj.count])
        .sort((a, b) => b[1] - a[1])[0]?.[0] || "-";

      const avgOutlier = filtered.reduce((acc, v) => acc + Number(v.outlier_score || 0), 0) / filtered.length;
      const winPace = topQ.reduce((acc, v) => acc + Number(v.avg_scene_duration || 0), 0) / topQ.length;
      const winFirst3 = topQ.reduce((acc, v) => acc + Number(v.first_3s_cuts || 0), 0) / topQ.length;
      const winTotCuts = topQ.reduce((acc, v) => acc + Number(v.total_cuts || 0), 0) / topQ.length;

      currentBench = { hook: winningHook, pace: winPace, first3: winFirst3 };

      document.getElementById("valHookWin").innerText = winningHook;
      document.getElementById("valPaceWin").innerText = `${winPace.toFixed(2)} sn / sahne`;
      document.getElementById("valFirst3Win").innerText = `${winFirst3.toFixed(1)} ${t.cuts}`;

      document.getElementById("kpiValVideos").innerText = filtered.length;
      document.getElementById("kpiValOutlier").innerText = `${avgOutlier.toFixed(1)}x`;
      document.getElementById("kpiValCuts").innerText = winTotCuts.toFixed(1);
      document.getElementById("kpiValDuration").innerText = `${winPace.toFixed(2)} sn`;

      // Breakout Top 6 Cards
      const top6 = sortedByOutlier.slice(0, 6);
      document.getElementById("breakoutGrid").innerHTML = top6.map((v, idx) => {
        const key = videoKey(v);
        const isSaved = Boolean(swipeFile[key]);
        const isTT = String(v.platform).toLowerCase() === "tiktok";
        return `
          <div class="glass-card rounded-2xl p-4 flex flex-col justify-between gap-3">
            <div>
              <div class="flex items-center justify-between gap-2 mb-2.5">
                <span class="px-2.5 py-0.5 rounded-full text-[11px] font-bold ${isTT ? 'bg-cyan-400/15 text-cyan-300' : 'bg-pink-500/20 text-pink-300'}">
                  ${escapeHtml(String(v.platform).toUpperCase())} • ${escapeHtml(v.niche)}
                </span>
                <span class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-amber-400/15 text-amber-300">
                  🔥 ${Number(v.outlier_score).toFixed(1)}x
                </span>
              </div>
              <h4 class="font-bold text-sm text-white line-clamp-2 min-h-[40px] mb-2">${escapeHtml(v.video_title)}</h4>
              <div class="text-xs text-slate-400 mb-2">
                🪝 <strong class="text-slate-200">${escapeHtml(getLocalizedHook(v.hook_type))}</strong> &nbsp;|&nbsp; ⚡ ${t.first_3s}: <b>${v.first_3s_cuts}</b> &nbsp;|&nbsp; ⏱️ <b>${v.avg_scene_duration}s</b>
              </div>
              <p class="text-xs text-slate-300 bg-slate-950/60 p-2.5 rounded-xl line-clamp-3">${escapeHtml(v.summary_text)}</p>
            </div>
            <div class="grid grid-cols-5 gap-2 pt-1">
              <button onclick='adaptInStudio(${JSON.stringify(v).replace(/'/g, "&#39;")})' class="col-span-3 py-2 rounded-xl bg-slate-800 hover:bg-cyan-400 hover:text-slate-950 text-xs font-bold text-cyan-300 transition">
                ${t.use_studio}
              </button>
              <button onclick='toggleSaveSwipe(${JSON.stringify(v).replace(/'/g, "&#39;")})' class="col-span-2 py-2 rounded-xl border ${isSaved ? 'bg-emerald-500/20 border-emerald-400/50 text-emerald-300' : 'bg-slate-900 border-slate-700 text-slate-200 hover:border-amber-400'} text-xs font-bold transition">
                ${isSaved ? t.saved_swipe : t.save_swipe}
              </button>
            </div>
          </div>
        `;
      }).join("");

      renderCharts(filtered);
      renderSwipeLibrary();
    }

    function renderCharts(filtered) {
      const ttPoints = filtered.filter(v => String(v.platform).toLowerCase() === "tiktok").map(v => ({
        x: Number(v.avg_scene_duration || 0),
        y: Math.max(1, Number(v.outlier_score || 1)),
        r: Math.min(18, Math.max(5, Math.log10(Math.max(100, Number(v.views || 100))) * 2.2)),
        title: v.video_title
      }));
      const igPoints = filtered.filter(v => String(v.platform).toLowerCase() !== "tiktok").map(v => ({
        x: Number(v.avg_scene_duration || 0),
        y: Math.max(1, Number(v.outlier_score || 1)),
        r: Math.min(18, Math.max(5, Math.log10(Math.max(100, Number(v.views || 100))) * 2.2)),
        title: v.video_title
      }));

      if (paceChartInst) paceChartInst.destroy();
      paceChartInst = new Chart(document.getElementById("paceChart"), {
        type: "bubble",
        data: {
          datasets: [
            { label: "TikTok", data: ttPoints, backgroundColor: "rgba(0, 242, 254, 0.65)", borderColor: "#00F2FE" },
            { label: "Instagram", data: igPoints, backgroundColor: "rgba(255, 42, 133, 0.65)", borderColor: "#FF2A85" }
          ]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { labels: { color: "#CBD5E1" } },
            tooltip: {
              callbacks: {
                label: ctx => `${ctx.raw.title.slice(0, 35)}... (${ctx.raw.x}s | ${ctx.raw.y}x)`
              }
            }
          },
          scales: {
            x: { ticks: { color: "#94A3B8" }, grid: { color: "rgba(255,255,255,0.06)" } },
            y: { type: "logarithmic", ticks: { color: "#94A3B8" }, grid: { color: "rgba(255,255,255,0.06)" } }
          }
        }
      });

      const counts = {};
      filtered.forEach(v => {
        const lh = getLocalizedHook(v.hook_type);
        counts[lh] = (counts[lh] || 0) + 1;
      });
      const sortedHooks = Object.entries(counts).sort((a, b) => b[1] - a[1]).slice(0, 8);

      if (hooksChartInst) hooksChartInst.destroy();
      hooksChartInst = new Chart(document.getElementById("hooksChart"), {
        type: "bar",
        data: {
          labels: sortedHooks.map(x => x[0]),
          datasets: [{
            data: sortedHooks.map(x => x[1]),
            backgroundColor: "#00F2FE",
            borderRadius: 6
          }]
        },
        options: {
          indexAxis: "y",
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { display: false } },
          scales: {
            x: { ticks: { color: "#94A3B8", maxTicksLimit: 6 }, grid: { color: "rgba(255,255,255,0.06)" } },
            y: { ticks: { color: "#E2E8F0" }, grid: { display: false } }
          }
        }
      });
    }

    function renderSwipeLibrary() {
      const t = I18N[currentLang];
      const onlySaved = document.getElementById("onlySavedToggle").checked;
      const savedList = Object.values(swipeFile);
      document.getElementById("swipeCountBadge").innerText = `⭐ ${savedList.length}`;

      const list = onlySaved ? savedList : getFilteredVideos();
      const emptyEl = document.getElementById("swipeEmptyMsg");
      const gridEl = document.getElementById("libraryGrid");

      if (!list.length) {
        emptyEl.classList.remove("hidden");
        gridEl.innerHTML = "";
        return;
      }
      emptyEl.classList.add("hidden");

      gridEl.innerHTML = list.map(v => {
        const key = videoKey(v);
        const isSaved = Boolean(swipeFile[key]);
        const isTT = String(v.platform).toLowerCase() === "tiktok";
        const steps = Array.isArray(v.montage_blueprint) ? v.montage_blueprint.slice(0, 4) : [];
        return `
          <div class="glass-card rounded-2xl p-5 flex flex-col justify-between gap-4">
            <div>
              <div class="flex items-center justify-between gap-2 mb-2.5">
                <span class="px-2.5 py-0.5 rounded-full text-xs font-bold ${isTT ? 'bg-cyan-400/15 text-cyan-300' : 'bg-pink-500/20 text-pink-300'}">
                  ${escapeHtml(String(v.platform).toUpperCase())} • ${escapeHtml(v.niche)}
                </span>
                <span class="px-2.5 py-0.5 rounded-full text-xs font-bold bg-amber-400/15 text-amber-300">
                  🔥 ${Number(v.outlier_score).toFixed(1)}x • 👁️ ${Number(v.views || 0).toLocaleString()}
                </span>
              </div>
              <h4 class="font-bold text-base text-white mb-1.5">${escapeHtml(v.video_title)}</h4>
              <div class="text-xs text-cyan-300 mb-2">
                🪝 ${escapeHtml(getLocalizedHook(v.hook_type))} &nbsp;|&nbsp; ✂️ ${v.total_cuts} ${t.cuts} (${v.avg_scene_duration}s) &nbsp;|&nbsp; ⚡ ${t.first_3s}: ${v.first_3s_cuts}
              </div>
              <p class="text-xs sm:text-sm text-slate-300 mb-3">${escapeHtml(v.summary_text)}</p>
              <ul class="text-xs text-slate-400 list-disc ps-4 space-y-1">
                ${steps.map(s => `<li>${escapeHtml(s)}</li>`).join("")}
              </ul>
            </div>
            <div class="grid grid-cols-5 gap-2 pt-1">
              <button onclick='adaptInStudio(${JSON.stringify(v).replace(/'/g, "&#39;")})' class="col-span-3 py-2 rounded-xl bg-slate-800 hover:bg-cyan-400 hover:text-slate-950 text-xs font-bold text-cyan-300 transition">
                ${t.use_studio}
              </button>
              <button onclick='toggleSaveSwipe(${JSON.stringify(v).replace(/'/g, "&#39;")})' class="col-span-2 py-2 rounded-xl border ${isSaved ? 'bg-emerald-500/20 border-emerald-400/50 text-emerald-300' : 'bg-slate-900 border-slate-700 text-slate-200 hover:border-amber-400'} text-xs font-bold transition">
                ${isSaved ? t.saved_swipe : t.save_swipe}
              </button>
            </div>
          </div>
        `;
      }).join("");
    }

    function toggleSaveSwipe(videoObj) {
      const key = videoKey(videoObj);
      if (swipeFile[key]) {
        delete swipeFile[key];
      } else {
        swipeFile[key] = videoObj;
      }
      localStorage.setItem("tp_swipe_file", JSON.stringify(swipeFile));
      renderDashboard();
    }

    function adaptInStudio(videoObj) {
      const t = I18N[currentLang];
      studioTemplate = videoObj;
      const banner = document.getElementById("studioLoadedBanner");
      banner.classList.remove("hidden");
      document.getElementById("studioLoadedText").innerText =
        `${t.studio_loaded} [${String(videoObj.platform).toUpperCase()}] ${String(videoObj.video_title).slice(0, 65)} (${videoObj.outlier_score}x)`;
      switchTab("studio");
      window.scrollTo({ top: 0, behavior: "smooth" });
    }

    function clearStudioTemplate() {
      studioTemplate = null;
      document.getElementById("studioLoadedBanner").classList.add("hidden");
    }

    async function generateStudioScript() {
      const t = I18N[currentLang];
      const topic = document.getElementById("studioTopicInput").value.trim();
      const duration = document.getElementById("studioDurSelect").value;
      if (!topic) return;

      const statusEl = document.getElementById("studioStatus");
      const outEl = document.getElementById("studioGuideOutput");
      statusEl.innerText = t.studio_spin;
      statusEl.classList.remove("hidden");

      const topPatterns = getFilteredVideos().slice(0, 4).map(v => ({
        hook: getLocalizedHook(v.hook_type),
        pace: v.avg_scene_duration,
        strategy: v.summary_text
      }));

      try {
        const res = await fetch("/api/studio/generate", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            topic,
            duration,
            lang_prompt: t.ai_prompt_lang,
            template: studioTemplate,
            top_patterns: topPatterns
          })
        });
        const data = await res.json();
        statusEl.classList.add("hidden");
        if (data.error) {
          alert(data.error);
          return;
        }
        outEl.innerHTML = marked.parse(data.production_guide || "");
        outEl.classList.remove("hidden");

        const editor = document.getElementById("tpEditor");
        editor.value = data.teleprompter_script || data.production_guide || "";
        editor.dataset.customized = "1";
        syncTeleprompterText();
      } catch (err) {
        statusEl.classList.add("hidden");
        alert(err);
      }
    }

    // TELEPROMPTER CONTROLS
    function syncTeleprompterText() {
      const raw = document.getElementById("tpEditor").value;
      document.getElementById("tpContent").innerHTML = escapeHtml(raw).replace(/\n/g, "<br>");
    }

    function toggleTpPlay() {
      const t = I18N[currentLang];
      tpPlaying = !tpPlaying;
      const btn = document.getElementById("tpPlayBtn");
      btn.innerText = tpPlaying ? t.tp_pause : t.tp_play;
      btn.className = tpPlaying
        ? "px-4 py-2 rounded-xl bg-pink-500 text-white font-extrabold text-xs"
        : "px-4 py-2 rounded-xl bg-cyan-400 text-slate-950 font-extrabold text-xs";

      if (tpPlaying) {
        tpTimer = setInterval(() => {
          const vp = document.getElementById("tpViewport");
          const spd = parseInt(document.getElementById("tpSpeed").value, 10);
          vp.scrollTop += spd * 0.65;
        }, 25);
      } else {
        clearInterval(tpTimer);
      }
    }

    function resetTpScroll() {
      if (tpPlaying) toggleTpPlay();
      document.getElementById("tpViewport").scrollTop = 0;
    }

    function updateTpFont(val) {
      document.getElementById("tpViewport").style.fontSize = `${val}px`;
    }

    function toggleTpMirror() {
      const checked = document.getElementById("tpMirror").checked;
      document.getElementById("tpContent").style.transform = checked ? "scaleX(-1)" : "none";
    }

    // AUDIT FUNCTIONS
    async function runQuickAudit() {
      const t = I18N[currentLang];
      const dur = Number(document.getElementById("myDur").value || 25);
      const f3 = Number(document.getElementById("myF3").value || 0);
      const tot = Math.max(1, Number(document.getElementById("myTot").value || 1));
      const hookTxt = document.getElementById("myHookInput").value.trim();

      const myPace = +(dur / tot).toFixed(2);
      const benchF3 = +currentBench.first3.toFixed(1);
      const benchPace = +currentBench.pace.toFixed(2);
      const score = Math.max(15, Math.min(98, Math.round(100 - Math.max(0, (benchF3 - f3) * 18) - Math.max(0, (myPace - benchPace) * 15))));

      const resBox = document.getElementById("quickAuditResult");
      resBox.classList.remove("hidden");
      resBox.innerHTML = `
        <div class="grid grid-cols-3 gap-2 text-center">
          <div class="bg-slate-950 p-3 rounded-xl border border-slate-800">
            <div class="text-[11px] text-slate-400">${t.first_3s}</div>
            <div class="text-lg font-extrabold text-white">${f3} <span class="text-xs text-slate-400">/ ${benchF3}</span></div>
          </div>
          <div class="bg-slate-950 p-3 rounded-xl border border-slate-800">
            <div class="text-[11px] text-slate-400">${t.m_duration}</div>
            <div class="text-lg font-extrabold text-cyan-300">${myPace}s <span class="text-xs text-slate-400">/ ${benchPace}s</span></div>
          </div>
          <div class="bg-slate-950 p-3 rounded-xl border border-slate-800">
            <div class="text-[11px] text-slate-400">Score</div>
            <div class="text-lg font-extrabold text-amber-300">${score}/100</div>
          </div>
        </div>
        <div id="hookAiFeedback" class="text-xs text-slate-300"></div>
      `;

      if (hookTxt) {
        const fbEl = document.getElementById("hookAiFeedback");
        fbEl.innerText = t.audit_spin;
        try {
          const r = await fetch("/api/audit/hook", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              hook_text: hookTxt,
              winning_hook: currentBench.hook,
              bench_f3: benchF3,
              lang_prompt: t.ai_prompt_lang
            })
          });
          const d = await r.json();
          fbEl.innerHTML = `<div class="markdown-body bg-slate-950/70 p-3 rounded-xl border border-slate-800 mt-2">${marked.parse(d.feedback || d.error || "")}</div>`;
        } catch (e) {
          fbEl.innerText = "";
        }
      }
    }

    async function runVideoAudit() {
      const t = I18N[currentLang];
      const fileInput = document.getElementById("auditVideoFile");
      if (!fileInput.files.length) return;

      const statusEl = document.getElementById("videoAuditStatus");
      const outEl = document.getElementById("videoAuditOutput");
      statusEl.innerText = t.audit_spin;
      statusEl.classList.remove("hidden");
      outEl.classList.add("hidden");

      const formData = new FormData();
      formData.append("file", fileInput.files[0]);
      formData.append("winning_pace", currentBench.pace);
      formData.append("winning_first3", currentBench.first3);
      formData.append("winning_hook", currentBench.hook);
      formData.append("lang_prompt", t.ai_prompt_lang);

      try {
        const res = await fetch("/api/audit/video", { method: "POST", body: formData });
        const data = await res.json();
        statusEl.classList.add("hidden");
        if (data.error) {
          alert(data.error);
          return;
        }
        outEl.innerHTML = marked.parse(data.report || "");
        outEl.classList.remove("hidden");
      } catch (err) {
        statusEl.classList.add("hidden");
        alert(err);
      }
    }

    // LIVE SCANNER
    async function runLiveScan() {
      const t = I18N[currentLang];
      const query = document.getElementById("liveQueryInput").value.trim();
      if (!query) return;

      const statusBox = document.getElementById("liveStatusBox");
      const grid = document.getElementById("liveResultsGrid");
      statusBox.innerText = t.live_spin;
      statusBox.classList.remove("hidden");
      grid.innerHTML = "";

      try {
        const res = await fetch("/api/live-scan", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            platform: document.getElementById("livePlatform").value,
            search_type: document.getElementById("liveMode").value,
            query,
            niche_label: document.getElementById("liveNicheInput").value.trim(),
            limit: Number(document.getElementById("liveLimit").value || 4),
            save_to_db: document.getElementById("liveSaveDb").checked
          })
        });
        const data = await res.json();
        if (data.error) {
          statusBox.innerText = `⚠️ ${data.error}`;
          return;
        }

        const results = data.results || [];
        statusBox.innerText = `✅ ${results.length} video analiz edildi (${data.saved_count} yeni kayıt '${data.niche}' kategorisine eklendi).`;

        grid.innerHTML = results.map(item => `
          <div class="glass-card rounded-2xl p-5 flex flex-col justify-between gap-3">
            <div>
              <div class="flex items-center justify-between gap-2 mb-2">
                <span class="px-2.5 py-0.5 rounded-full text-xs font-bold bg-cyan-400/15 text-cyan-300">${escapeHtml(item.hook_type)}</span>
                <span class="px-2.5 py-0.5 rounded-full text-xs font-bold bg-amber-400/15 text-amber-300">🔥 ${item.outlier_score}x • 👁️ ${Number(item.views).toLocaleString()}</span>
              </div>
              <h4 class="font-bold text-sm text-white mb-1.5">${escapeHtml(item.video_title)}</h4>
              <div class="text-xs text-slate-400 mb-2">✂️ ${item.total_cuts} ${t.cuts} (${item.avg_scene_duration}s) &nbsp;|&nbsp; ⚡ ${t.first_3s}: ${item.first_3s_cuts}</div>
              <p class="text-xs text-slate-300 mb-2">${escapeHtml(item.summary_text)}</p>
              <ul class="text-xs text-slate-400 list-disc ps-4 space-y-1">
                ${(item.montage_blueprint || []).map(s => `<li>${escapeHtml(s)}</li>`).join("")}
              </ul>
            </div>
            <div class="flex flex-wrap gap-2 pt-2">
              <button onclick='adaptInStudio(${JSON.stringify(item).replace(/'/g, "&#39;")})' class="flex-1 py-2 rounded-xl bg-cyan-400 text-slate-950 font-extrabold text-xs">
                ${t.use_studio}
              </button>
              <button onclick='toggleSaveSwipe(${JSON.stringify(item).replace(/'/g, "&#39;")})' class="px-3 py-2 rounded-xl bg-slate-800 text-slate-200 font-bold text-xs">
                ${t.save_swipe}
              </button>
              ${item.url ? `<a href="${escapeHtml(item.url)}" target="_blank" class="px-3 py-2 rounded-xl border border-slate-700 text-xs font-bold text-cyan-300">🔗</a>` : ""}
            </div>
          </div>
        `).join("");

        if (data.saved_count > 0) {
          fetchData(true);
        }
      } catch (err) {
        statusBox.innerText = `⚠️ ${err}`;
      }
    }

    // INIT
    applyTranslations();
    fetchData(true);
  </script>
</body>
</html>
