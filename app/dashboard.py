def translate_hook_type(raw_hook: str, lang_code: str = "tr") -> str:
    if not raw_hook:
        raw_hook = ""
    h = raw_hook.lower()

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
        "shock": {
            "tr": "Şok & Ters Köşe",
            "en": "Shock & Plot Twist",
            "ar": "صدمة ومفاجأة",
            "hi": "शॉक और ट्विस्ट",
        },
        "curiosity": {
            "tr": "Merak & Gizem",
            "en": "Curiosity & Mystery",
            "ar": "الفضول والغموض",
            "hi": "जिज्ञासा और रहस्य",
        },
        "proof": {
            "tr": "Gelir & Somut Kanıt",
            "en": "Income & Proof",
            "ar": "إثبات الدخل والنتائج",
            "hi": "आय और ठोस प्रमाण",
        },
        "emotion": {
            "tr": "Duygusal & İlham",
            "en": "Emotional & Story",
            "ar": "عاطفي وإلهام",
            "hi": "भावनात्मक कहानी",
        },
        "challenge": {
            "tr": "Sert Gerçek & Meydan Okuma",
            "en": "Harsh Truth & Challenge",
            "ar": "حقيقة صادمة وتحدي",
            "hi": "कड़वा सच और चुनौती",
        },
        "comparison": {
            "tr": "Kıyaslama & Liste",
            "en": "Comparison & List",
            "ar": "مقارنة وقائمة",
            "hi": "तुलना और सूची",
        },
        "humor": {
            "tr": "Mizah & Skeç",
            "en": "Humor & Skit",
            "ar": "فكاهة وتمثيل",
            "hi": "हास्य और स्किट",
        },
        "general": {
            "tr": "Doğrudan Değer & İpucu",
            "en": "Direct Value & Tip",
            "ar": "قيمة مباشرة ونصيحة",
            "hi": "सीधा मूल्य और टिप",
        },
    }
    return translations[key].get(lang_code, translations[key]["en"])
