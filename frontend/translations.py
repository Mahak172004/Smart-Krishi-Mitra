"""
Bilingual Dictionary (English and Hindi) for Smart Krishi Mitra
"""

TRANSLATIONS = {
    "app_title": {
        "en": "Smart Krishi Mitra",
        "hi": "स्मार्ट कृषि मित्र"
    },
    "app_subtitle": {
        "en": "AI-Powered Smart Advisory Platform for Farmers",
        "hi": "किसानों के लिए कृत्रिम बुद्धिमत्ता (AI) आधारित डिजिटल कृषि सलाहकार"
    },
    "nav_dashboard": {
        "en": "🌾 Dashboard",
        "hi": "🌾 मुख्य पृष्ठ (Dashboard)"
    },
    "nav_weather": {
        "en": "⛅ Weather Advisory",
        "hi": "⛅ मौसम सलाह"
    },
    "nav_mandi": {
        "en": "📊 Mandi Prices",
        "hi": "📊 मंडी भाव"
    },
    "nav_crop_advisory": {
        "en": "🌱 Crop & Fertilizer Advisory",
        "hi": "🌱 फसल व उर्वरक सलाह"
    },
    "nav_pest_detection": {
        "en": "🔍 AI Pest & Disease Detection",
        "hi": "🔍 AI कीट व रोग पहचान"
    },
    "nav_chatbot": {
        "en": "🎙️ Kisan Sahayak Bot",
        "hi": "🎙️ किसान सहायक (आवाज/चैट)"
    },
    "nav_schemes": {
        "en": "🏛️ Govt Schemes",
        "hi": "🏛️ सरकारी योजनाएं"
    },
    "select_language": {
        "en": "Select Language / भाषा चुनें",
        "hi": "भाषा चुनें / Select Language"
    },
    "select_district": {
        "en": "Select Your District",
        "hi": "अपना जिला चुनें"
    },
    "temperature": {
        "en": "Temperature",
        "hi": "तापमान"
    },
    "humidity": {
        "en": "Humidity",
        "hi": "हवा में नमी"
    },
    "rainfall_prob": {
        "en": "Rainfall Chance",
        "hi": "बारिश की संभावना"
    },
    "wind_speed": {
        "en": "Wind Speed",
        "hi": "हवा की गति"
    },
    "spray_status": {
        "en": "Pesticide Spray Feasibility",
        "hi": "कीटनाशक छिड़काव अनुकूलता"
    },
    "irrigation_advice": {
        "en": "Irrigation Guidance",
        "hi": "सिंचाई मार्गदर्शन"
    },
    "filter_state": {
        "en": "Filter by State",
        "hi": "राज्य अनुसार देखें"
    },
    "filter_commodity": {
        "en": "Filter by Crop",
        "hi": "फसल अनुसार देखें"
    },
    "modal_price": {
        "en": "Modal Price",
        "hi": "औसत मंडी भाव"
    },
    "min_max": {
        "en": "Min - Max",
        "hi": "न्यूनतम - अधिकतम"
    },
    "soil_type": {
        "en": "Select Soil Type",
        "hi": "मिट्टी का प्रकार चुनें"
    },
    "season": {
        "en": "Select Farming Season",
        "hi": "खेती का मौसम चुनें"
    },
    "farm_acres": {
        "en": "Farm Size (in Acres)",
        "hi": "खेत का क्षेत्रफल (एकड़ में)"
    },
    "calculate_fertilizer_btn": {
        "en": "Calculate Required Fertilizers",
        "hi": "उर्वरक मात्रा की गणना करें"
    },
    "upload_leaf_photo": {
        "en": "Upload Crop Leaf Photo",
        "hi": "फसल की पत्ती की फोटो अपलोड करें"
    },
    "or_choose_sample": {
        "en": "Or Choose a Demo Sample Image:",
        "hi": "या नीचे दिए गए डेमो सैम्पल में से चुनें:"
    },
    "analyze_leaf_btn": {
        "en": "🔍 Diagnose Disease with AI",
        "hi": "🔍 AI से रोग की जांच करें"
    },
    "diagnosis_result": {
        "en": "AI Diagnosis Report",
        "hi": "AI रोग निदान रिपोर्ट"
    },
    "confidence_level": {
        "en": "AI Confidence",
        "hi": "विश्वसनीयता दर"
    },
    "severity_level": {
        "en": "Severity",
        "hi": "गंभीरता"
    },
    "organic_solution": {
        "en": "🌿 Organic / Biological Treatment",
        "hi": "🌿 जैविक व देसी उपचार"
    },
    "chemical_solution": {
        "en": "🧪 Chemical Treatment & Dose",
        "hi": "🧪 रासायनिक उपचार व सही मात्रा"
    },
    "prevention_tips": {
        "en": "🛡️ Preventive Measures",
        "hi": "🛡️ रोकथाम के उपाय"
    },
    "ask_bot_placeholder": {
        "en": "Ask any farming question in Hindi or English...",
        "hi": "खेती, खाद, मौसम, मंडी या बीमारी के बारे में कोई भी सवाल पूछें..."
    },
    "send_btn": {
        "en": "Ask Question",
        "hi": "सवाल पूछें"
    },
    "listen_voice": {
        "en": "🔊 Listen to Advice",
        "hi": "🔊 आवाज में सुनें"
    }
}

def t(key: str, lang: str = "hi") -> str:
    """Helper function to fetch translated text."""
    entry = TRANSLATIONS.get(key)
    if not entry:
        return key
    return entry.get(lang, entry.get("en", key))
