"""
Kisan Sahayak - Voice & Text AI Chatbot Engine
Supports Hindi & English queries with automatic text-to-speech (gTTS).
Answers questions on weather, mandi rates, pests, fertilizers, and govt schemes.
"""
import io
import re
import tempfile
import os
from typing import Dict, Any, Optional
from gtts import gTTS
from .mock_data import BOT_FAQ, MANDI_DATA, DISTRICT_WEATHER, CROP_PROFILES, GOV_SCHEMES

def clean_text(text: str) -> str:
    return text.lower().strip()

def generate_voice_audio(text: str, lang: str = "hi") -> Optional[str]:
    """
    Generates an MP3 audio file using gTTS for voice feedback.
    Returns path to temporary audio file.
    """
    try:
        # If Hindi characters present, use hi, else lang
        has_hindi = any('\u0900' <= char <= '\u097F' for char in text)
        tts_lang = "hi" if has_hindi or lang == "hi" else "en"
        
        # Clean text from special markdown asterisks
        clean_speech = re.sub(r'[*_#`]', '', text)
        # Limit length to 350 chars for fast speech synthesis
        clean_speech = clean_speech[:350]

        tts = gTTS(text=clean_speech, lang=tts_lang, slow=False)
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        tts.save(temp_file.name)
        return temp_file.name
    except Exception as e:
        print(f"TTS generation error: {e}")
        return None


def get_chatbot_response(query: str, preferred_lang: str = "hi") -> Dict[str, Any]:
    """
    Intelligent bilingual response engine for agricultural queries.
    """
    q = clean_text(query)
    
    # 1. Check keyword matching against FAQ
    for entry in BOT_FAQ:
        for kw in entry["keywords"]:
            if kw.lower() in q:
                ans = entry["answer_hi"] if preferred_lang == "hi" else entry["answer_en"]
                return {
                    "query": query,
                    "response": ans,
                    "lang": preferred_lang,
                    "category": "faq_match"
                }

    # 2. Check for specific crop query
    for crop_name, details in CROP_PROFILES.items():
        crop_clean = crop_name.split()[0].lower()
        if crop_clean in q or (len(crop_name.split()) > 1 and crop_name.split()[1].replace("(", "").replace(")", "").lower() in q):
            if preferred_lang == "hi":
                resp = (
                    f"🌾 **{crop_name} की जानकारी:**\n"
                    f"• उपयुक्त मौसम: {details['season']}\n"
                    f"• बुवाई का समय: {details['sowing_time']}\n"
                    f"• उर्वरक मात्रा: {details['urea_per_acre']} यूरिया, {details['dap_per_acre']} डीएपी प्रति एकड़\n"
                    f"• मुख्य किस्में: {', '.join(details['best_varieties'][:3])}\n"
                    f"• सलाह: {details['guidance_hi']}"
                )
            else:
                resp = (
                    f"🌾 **Information for {crop_name}:**\n"
                    f"• Suitable Season: {details['season']}\n"
                    f"• Sowing Window: {details['sowing_time']}\n"
                    f"• Fertilizer: {details['urea_per_acre']} Urea, {details['dap_per_acre']} DAP per acre\n"
                    f"• Varieties: {', '.join(details['best_varieties'][:3])}\n"
                    f"• Tip: {details['guidance_en']}"
                )
            return {
                "query": query,
                "response": resp,
                "lang": preferred_lang,
                "category": "crop_info"
            }

    # 3. Check for Mandi query
    if any(w in q for w in ["mandi", "bhav", "price", "rate", "मंडी", "भाव"]):
        sample_rates = "\n".join([f"• {m['commodity']} ({m['market']}): ₹{m['modal_price']}/क्विंटल" for m in MANDI_DATA[:4]])
        if preferred_lang == "hi":
            resp = f"📊 **आज के प्रमुख मंडी भाव:**\n{sample_rates}\n\nविस्तृत भाव देखने के लिए 'मंडी भाव' पेज देखें।"
        else:
            resp = f"📊 **Today's Key Mandi Prices:**\n{sample_rates}\n\nVisit the Mandi Prices section for all markets."
        return {
            "query": query,
            "response": resp,
            "lang": preferred_lang,
            "category": "mandi"
        }

    # 4. Check for Weather query
    if any(w in q for w in ["weather", "rain", "barish", "mausam", "मौसम", "पानी"]):
        indore_w = DISTRICT_WEATHER["Indore"]
        if preferred_lang == "hi":
            resp = (
                f"⛅ **आज का मौसम (मध्य प्रदेश):**\n"
                f"• तापमान: {indore_w['temp']}°C\n"
                f"• नमी: {indore_w['humidity']}%\n"
                f"• बारिश संभावना: {indore_w['rainfall_prob']}%\n"
                f"• सलाह: {indore_w['spray_advisory_hi']}"
            )
        else:
            resp = (
                f"⛅ **Weather Update (Central India):**\n"
                f"• Temp: {indore_w['temp']}°C\n"
                f"• Humidity: {indore_w['humidity']}%\n"
                f"• Rain Probability: {indore_w['rainfall_prob']}%\n"
                f"• Spraying Advisory: {indore_w['spray_advisory']}"
            )
        return {
            "query": query,
            "response": resp,
            "lang": preferred_lang,
            "category": "weather"
        }

    # 5. Default agricultural assistant fallback
    if preferred_lang == "hi":
        resp = (
            "नमस्ते किसान मित्र! मैं 'स्मार्ट कृषि मित्र' का डिजिटल सहायक हूँ। "
            "आप मुझसे मौसम, मंडी भाव (सोयाबीन, गेहूं, चना), खाद-उर्वरक की सही मात्रा, "
            "फसल रोगों का इलाज (अगेती झुलसा, पीला रतुआ) या सरकारी योजनाओं (PM-KISAN, KCC) के बारे में पूछ सकते हैं।"
        )
    else:
        resp = (
            "Hello Farmer friend! I am your 'Smart Krishi Mitra' AI assistant. "
            "You can ask me about live weather forecasts, mandi prices (Wheat, Soybean, Gram), "
            "fertilizer dosage, crop disease diagnosis and remedies, or PM-KISAN schemes."
        )

    return {
        "query": query,
        "response": resp,
        "lang": preferred_lang,
        "category": "general"
    }
