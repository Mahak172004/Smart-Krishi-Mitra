"""
Kisan Sahayak Chatbot Component for Smart Krishi Mitra
Supports text input, preset quick questions, and Text-To-Speech (gTTS) audio playback.
"""
import streamlit as st
import os
import requests
from ..translations import t
from backend.chatbot_engine import get_chatbot_response, generate_voice_audio

API_URL = "http://127.0.0.1:8000"

def query_backend_bot(query: str, lang: str):
    try:
        res = requests.post(
            f"{API_URL}/api/chatbot",
            json={"query": query, "lang": lang, "generate_voice": False},
            timeout=2
        )
        if res.status_code == 200:
            return res.json()["response"]
    except Exception:
        pass
    return get_chatbot_response(query, lang)["response"]

def render_chatbot_view(lang: str = "hi"):
    st.subheader(f"🎙️ {t('nav_chatbot', lang)}")

    st.markdown(
        "🌾 **" + 
        ("किसान सहायक - बोलकर या लिखकर अपनी भाषा (हिंदी/English) में कृषि परामर्श प्राप्त करें" if lang == "hi" 
         else "Kisan Sahayak - Multilingual Voice & Text AI Chatbot for Farmers") + 
        "**"
    )

    # Initialize chat history
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {
                "role": "assistant",
                "content": (
                    "राम-राम किसान भाई! मैं आपका डिजिटल कृषि सहायक हूँ। 🙏\n\n"
                    "आप मुझसे मौसम, मंडी भाव (सोयाबीन, गेहूं, चना), खाद की मात्रा, फसल के कीड़े-रोग या सरकारी योजनाओं के बारे में पूछ सकते हैं।"
                    if lang == "hi" else
                    "Namaste Farmer Friend! I am your Smart Krishi Mitra Assistant. 🙏\n\n"
                    "Ask me anything regarding weather, mandi rates, fertilizer calculation, crop disease diagnosis, or govt schemes."
                ),
                "audio": None
            }
        ]

    # Quick suggestion chips
    st.markdown("💡 " + ("त्वरित प्रश्न (Quick Questions):" if lang == "hi" else "Quick Suggested Questions:"))
    chips = [
        "आज सोयाबीन का मंडी भाव क्या है?",
        "गेहूं में कितना यूरिया और डीएपी डालना चाहिए?",
        "टमाटर में झुलसा रोग लगा है, क्या दवा डालें?",
        "आज कीटनाशक छिड़काव के लिए मौसम कैसा है?",
        "PM किसान योजना की अगली किस्त कब आएगी?"
    ] if lang == "hi" else [
        "What is today's Soybean mandi price?",
        "How much Urea and DAP for 2 acres Wheat?",
        "What is the cure for Tomato Early Blight?",
        "Is the weather suitable for pesticide spray today?",
        "How to apply for PM-KISAN scheme?"
    ]

    c_chips = st.columns(len(chips))
    chip_clicked = None
    for idx, c_text in enumerate(chips):
        with c_chips[idx]:
            if st.button(c_text, key=f"chip_{idx}"):
                chip_clicked = c_text

    # Render previous messages
    for msg_idx, msg in enumerate(st.session_state.chat_history):
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg.get("audio") and os.path.exists(msg["audio"]):
                st.audio(msg["audio"], format="audio/mp3")

    # Chat Input Box
    user_prompt = st.chat_input(t("ask_bot_placeholder", lang))
    active_prompt = chip_clicked or user_prompt

    if active_prompt:
        # Add user prompt
        st.session_state.chat_history.append({"role": "user", "content": active_prompt, "audio": None})
        with st.chat_message("user"):
            st.markdown(active_prompt)

        # Generate response
        with st.chat_message("assistant"):
            with st.spinner("🤖 " + ("सलाह तैयार की जा रही है..." if lang == "hi" else "Generating advice...")):
                bot_reply = query_backend_bot(active_prompt, lang)
                st.markdown(bot_reply)

                # Generate voice audio
                audio_file = generate_voice_audio(bot_reply, lang=lang)
                if audio_file and os.path.exists(audio_file):
                    st.audio(audio_file, format="audio/mp3")
                
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": bot_reply,
                    "audio": audio_file
                })
