"""
AI Pest & Disease Detection Component for Smart Krishi Mitra
"""
import streamlit as st
import os
import io
import requests
from PIL import Image
from ..translations import t
from backend.pest_classifier import analyze_leaf_image
from backend.chatbot_engine import generate_voice_audio

API_URL = "http://127.0.0.1:8000"

SAMPLE_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "data", "sample_leaves")

def get_sample_path(filename: str) -> str:
    return os.path.join(SAMPLE_DIR, filename)

def run_pest_detection(img_bytes: bytes, filename: str = ""):
    try:
        files = {"image": (filename or "leaf.jpg", img_bytes, "image/jpeg")}
        res = requests.post(f"{API_URL}/api/pest-detect", files=files, timeout=4)
        if res.status_code == 200:
            return res.json()
    except Exception:
        pass
    return analyze_leaf_image(img_bytes, filename=filename)

def render_pest_detection(lang: str = "hi"):
    st.subheader(f"🔍 {t('nav_pest_detection', lang)}")

    st.markdown(
        "🌾 **" + 
        ("फसल की पत्ती की फोटो से तुरंत रोग पहचानें और जैविक व रासायनिक उपचार प्राप्त करें" if lang == "hi" 
         else "Upload a leaf photo for instant AI pest/disease diagnosis and dual organic/chemical treatment advice") + 
        "**"
    )

    col_up, col_preview = st.columns([1.2, 1])
    
    selected_bytes = None
    image_display = None
    active_filename = ""

    with col_up:
        uploaded_file = st.file_uploader(
            f"📸 {t('upload_leaf_photo', lang)} (JPG / PNG)",
            type=["jpg", "jpeg", "png", "webp"]
        )

        st.markdown(f"**{t('or_choose_sample', lang)}**")
        demo_cols = st.columns(4)
        
        sample_chosen = None
        with demo_cols[0]:
            if st.button("🍅 " + ("टमाटर झुलसा" if lang == "hi" else "Tomato Blight")):
                sample_chosen = "tomato_early_blight.jpg"
        with demo_cols[1]:
            if st.button("🌾 " + ("गेहूं रतुआ" if lang == "hi" else "Wheat Rust")):
                sample_chosen = "wheat_yellow_rust.jpg"
        with demo_cols[2]:
            if st.button("🌿 " + ("सोयाबीन मोज़ेक" if lang == "hi" else "Soybean Mosaic")):
                sample_chosen = "soybean_yellow_mosaic.jpg"
        with demo_cols[3]:
            if st.button("🌱 " + ("स्वस्थ पत्ती" if lang == "hi" else "Healthy Leaf")):
                sample_chosen = "healthy_leaf.jpg"

        if uploaded_file is not None:
            selected_bytes = uploaded_file.getvalue()
            active_filename = uploaded_file.name
            image_display = Image.open(uploaded_file)
        elif sample_chosen:
            path = get_sample_path(sample_chosen)
            active_filename = sample_chosen
            if os.path.exists(path):
                with open(path, "rb") as f:
                    selected_bytes = f.read()
                image_display = Image.open(path)

    with col_preview:
        if image_display:
            st.image(image_display, caption=("जांच हेतु चुनी गई पत्ती" if lang == "hi" else "Selected Leaf Sample"), use_container_width=True)
        else:
            st.info("👈 " + ("कृपया ऊपर से फोटो अपलोड करें या डेमो बटन दबाएं।" if lang == "hi" else "Upload a leaf image or click a demo sample above."))

    if selected_bytes:
        st.markdown("---")
        with st.spinner("🤖 " + ("AI न्यूरल मॉडल द्वारा पत्ती का परीक्षण किया जा रहा है..." if lang == "hi" else "Analyzing leaf spectral features with AI model...")):
            result = run_pest_detection(selected_bytes, filename=active_filename)

        if result.get("status") == "success":
            name = result["disease_name_hi"] if lang == "hi" else result["disease_name_en"]
            symptoms = result["symptoms_hi"] if lang == "hi" else result["symptoms_en"]
            org_cure = result["organic_treatment_hi"] if lang == "hi" else result["organic_treatment_en"]
            chem_cure = result["chemical_treatment_hi"] if lang == "hi" else result["chemical_treatment_en"]
            prev = result["prevention_hi"] if lang == "hi" else result["prevention_en"]
            
            sev = result["severity"]
            sev_bg = "#fee2e2" if "High" in sev or "Critical" in sev else ("#dcfce7" if "None" in sev else "#ffedd5")
            sev_fg = "#dc2626" if "High" in sev or "Critical" in sev else ("#16a34a" if "None" in sev else "#ea580c")

            # Diagnosis Header Card with High Contrast
            st.markdown(f"""
            <div style="background: #ffffff; border: 2px solid #cbd5e1; border-left: 6px solid #0284c7; padding: 22px 26px; border-radius: 14px; margin-bottom: 20px; box-shadow: 0 4px 10px rgba(0,0,0,0.06);">
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px;">
                    <div>
                        <span style="background:{sev_bg}; color:{sev_fg}; padding:5px 14px; border-radius:12px; font-size:13px; font-weight:800; border:1px solid rgba(0,0,0,0.06);">
                            {'गंभीरता' if lang=='hi' else 'Severity'}: {sev}
                        </span>
                        <h2 style="margin: 10px 0 6px 0; color:#0f172a; font-weight:900; font-size:28px;">{name}</h2>
                        <p style="margin:0; color:#334155; font-size:15px; font-weight:600;">
                            <b>{'रोगजनक (Pathogen)' if lang=='hi' else 'Pathogen'}:</b> <span style="color:#0f172a;">{result['pathogen']}</span> | 
                            <b>{'प्रभावित फसल' if lang=='hi' else 'Crop'}:</b> <span style="color:#0f172a;">{result['target_crop']}</span>
                        </p>
                    </div>
                    <div style="text-align:right;">
                        <div style="font-size:42px; font-weight:900; color:#16a34a;">{result['confidence']}%</div>
                        <small style="color:#64748b; font-weight:700; font-size:13px;">{'AI विश्वसनीयता (Confidence)' if lang=='hi' else 'Model Confidence'}</small>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Voice Audio Button
            voice_text = f"रोग का नाम: {name}। लक्षण: {symptoms}। जैविक उपचार: {org_cure}। रासायनिक उपचार: {chem_cure}"
            if st.button("🔊 " + ("सलाह को आवाज में सुनें (Listen in Audio)" if lang == "hi" else "Listen to Audio Diagnosis")):
                with st.spinner("🎙️ " + ("आवाज तैयार की जा रही है..." if lang == "hi" else "Generating speech...")):
                    audio_path = generate_voice_audio(voice_text, lang=lang)
                    if audio_path and os.path.exists(audio_path):
                        st.audio(audio_path, format="audio/mp3")

            # Symptoms
            st.markdown(f"""
            <div style="background-color: #fff7ed; border-left: 6px solid #f97316; border: 1.5px solid #fed7aa; padding: 16px 20px; border-radius: 10px; margin-bottom: 16px;">
                <h4 style="margin: 0 0 6px 0; color: #9a3412; font-weight:800;">🔍 {'लक्षण पहचान' if lang == 'hi' else 'Identified Symptoms'}:</h4>
                <p style="margin: 0; color: #7c2d12; font-size: 15px; font-weight: 500; line-height:1.5;">{symptoms}</p>
            </div>
            """, unsafe_allow_html=True)

            # Treatments Columns
            t_col1, t_col2 = st.columns(2)
            with t_col1:
                st.markdown(f"""
                <div style="background-color: #f0fdf4; border: 1.5px solid #bbf7d0; border-left: 6px solid #16a34a; border-radius: 12px; padding: 18px 22px; height: 100%;">
                    <h4 style="margin:0 0 10px 0; color: #14532d; font-weight:800;">🌿 {t('organic_solution', lang)}</h4>
                    <p style="margin:0; color: #166534; font-size: 15px; line-height: 1.6; font-weight: 500;">{org_cure}</p>
                    <div style="margin-top:14px; font-size:13px; color: #15803d; font-weight:800;">✅ पर्यावरण के लिए सुरक्षित व कम खर्च</div>
                </div>
                """, unsafe_allow_html=True)

            with t_col2:
                st.markdown(f"""
                <div style="background-color: #eff6ff; border: 1.5px solid #bfdbfe; border-left: 6px solid #2563eb; border-radius: 12px; padding: 18px 22px; height: 100%;">
                    <h4 style="margin:0 0 10px 0; color: #1e40af; font-weight:800;">🧪 {t('chemical_solution', lang)}</h4>
                    <p style="margin:0; color: #1e3a8a; font-size: 15px; line-height: 1.6; font-weight: 500;">{chem_cure}</p>
                    <div style="margin-top:14px; font-size:13px; color: #2563eb; font-weight:800;">⚠️ अनुशंसित मात्रा से अधिक न छिड़कें</div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown(f"""
            <div style="background-color: #f8fafc; border: 1.5px solid #cbd5e1; border-left: 6px solid #64748b; border-radius: 10px; padding: 14px 20px; margin-top: 16px;">
                <b style="color:#0f172a; font-size: 15px; font-weight:800;">🛡️ {t('prevention_tips', lang)}:</b>
                <span style="color:#334155; font-size:15px; font-weight: 500;"> {prev}</span>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.error(result.get("message", "Error analyzing image"))
