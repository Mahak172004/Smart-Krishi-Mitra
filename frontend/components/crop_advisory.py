"""
Crop & Fertilizer Advisory Component for Smart Krishi Mitra
"""
import streamlit as st
import requests
from ..translations import t
from backend.mock_data import CROP_PROFILES
from backend.advisory_engine import recommend_crops, calculate_fertilizer, SOIL_TYPES, SEASONS

API_URL = "http://127.0.0.1:8000"

def fetch_fertilizer(crop: str, acres: float):
    try:
        res = requests.post(f"{API_URL}/api/fertilizer-calculator", json={"crop": crop, "acres": acres}, timeout=2)
        if res.status_code == 200:
            return res.json()
    except Exception:
        pass
    return calculate_fertilizer(crop, acres)

def render_crop_advisory(lang: str = "hi"):
    st.subheader(f"🌱 {t('nav_crop_advisory', lang)}")

    tab1, tab2 = st.tabs([
        ("🌾 फसल चयन सलाह (Crop Recommendation)" if lang == "hi" else "🌾 Crop Suitability Advisor"),
        ("⚖️ सटीक खाद कैलकुलेटर (Fertilizer Calculator)" if lang == "hi" else "⚖️ Fertilizer & NPK Calculator")
    ])

    # Tab 1: Crop Suitability
    with tab1:
        st.markdown(
            "##### " + 
            ("अपनी मिट्टी और मौसम के आधार पर सबसे उपयुक्त फसलें और किस्में चुनें" if lang == "hi" 
             else "Select the best yielding crops and varieties based on your soil and season")
        )

        col_s1, col_s2, col_s3 = st.columns(3)
        with col_s1:
            sel_soil = st.selectbox(f"🌍 {t('soil_type', lang)}", SOIL_TYPES, index=0)
        with col_s2:
            sel_season = st.selectbox(f"⛅ {t('season', lang)}", SEASONS, index=0)
        with col_s3:
            water_options = ["High (नहर/ट्यूबवेल)", "Medium (सीमित सिंचाई)", "Rainfed (केवल वर्षा आधारित)"] if lang == "hi" else ["High (Canal/Tubewell)", "Medium (2-3 Irrigations)", "Rainfed"]
            sel_water = st.selectbox("💧 " + ("पानी की उपलब्धता" if lang == "hi" else "Water Availability"), water_options, index=1)

        recommendations = recommend_crops(sel_soil, sel_season, sel_water)

        st.markdown("---")
        st.markdown(f"#### 🏆 " + ("अनुशंसित फसलें" if lang == "hi" else "Recommended Crops"))

        for crop in recommendations:
            badge_bg = "#dcfce7" if crop["suitability"] == "Highly Suitable" else "#fef9c3"
            badge_fg = "#166534" if crop["suitability"] == "Highly Suitable" else "#854d0e"
            suit_text = "अति उपयुक्त (Best Match)" if crop["suitability"] == "Highly Suitable" else "उपयुक्त (Good Match)"
            if lang != "hi":
                suit_text = crop["suitability"]

            guide = crop["guidance_hi"] if lang == "hi" else crop["guidance_en"]

            st.markdown(f"""
            <div style="background: #ffffff; border: 1.5px solid #cbd5e1; border-left: 6px solid #16a34a; border-radius: 14px; padding: 18px 22px; margin-bottom: 16px; box-shadow: 0 2px 8px rgba(0,0,0,0.06);">
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
                    <h3 style="margin:0; color:#0f172a; font-size:22px; font-weight:800;">🌾 {crop['crop']}</h3>
                    <span style="background:{badge_bg}; color:{badge_fg}; padding:5px 14px; border-radius:16px; font-weight:800; font-size:13px; border:1px solid rgba(0,0,0,0.05);">
                        {suit_text}
                    </span>
                </div>
                <div style="margin: 12px 0; display:flex; gap: 20px; flex-wrap:wrap; font-size:14px; color:#334155;">
                    <div>⏱️ <b style="color:#0f172a;">अवधि:</b> {crop['duration']}</div>
                    <div>🗓️ <b style="color:#0f172a;">बुवाई समय:</b> {crop['sowing_time']}</div>
                    <div>📊 <b style="color:#0f172a;">अनुमानित उत्पादन:</b> {crop['expected_yield']}</div>
                    <div>💧 <b style="color:#0f172a;">जल आवश्यकता:</b> {crop['water_req']}</div>
                </div>
                <div style="background-color: #f8fafc; border: 1px solid #e2e8f0; padding: 12px 16px; border-radius: 8px; font-size:14px; color:#1e293b; margin-top:8px;">
                    <b style="color:#0284c7;">🌾 अनुशंसित किस्में:</b> {', '.join(crop['varieties'])}
                    <br>
                    <b style="color:#16a34a;">💡 कृषि सलाह:</b> {guide}
                </div>
            </div>
            """, unsafe_allow_html=True)

    # Tab 2: Fertilizer Calculator
    with tab2:
        st.markdown(
            "##### " + 
            ("खेत के रकबे (एकड़) के अनुसार यूरिया, डीएपी, पोटाश व जैविक खाद की सटीक मात्रा" if lang == "hi" 
             else "Precision dosage of Urea, DAP, MOP, and Organic fertilizers by acreage")
        )

        col_c1, col_c2 = st.columns([1.5, 1])
        with col_c1:
            crop_choice = st.selectbox(
                "🌾 " + ("फसल चुनें" if lang == "hi" else "Select Target Crop"),
                list(CROP_PROFILES.keys()),
                index=0
            )
        with col_c2:
            acres = st.number_input(
                f"🚜 {t('farm_acres', lang)}",
                min_value=0.5,
                max_value=100.0,
                value=2.0,
                step=0.5
            )

        fert = fetch_fertilizer(crop_choice, acres)

        st.markdown("---")
        st.markdown(f"#### 📦 " + (f"{crop_choice} ({acres} एकड़) हेतु आवश्यक खाद बोरी" if lang == "hi" else f"Required Fertilizer for {crop_choice} ({acres} Acres)"))

        f1, f2, f3, f4 = st.columns(4)
        with f1:
            st.metric(
                label="यूरिया (45 kg बोरी)" if lang == "hi" else "Urea (45 kg bags)",
                value=f"{fert['urea']['bags_45kg']} बोरियां",
                delta=f"{fert['urea']['total_kg']} kg कुल"
            )
        with f2:
            st.metric(
                label="डीएपी (50 kg बोरी)" if lang == "hi" else "DAP (50 kg bags)",
                value=f"{fert['dap']['bags_50kg']} बोरियां",
                delta=f"{fert['dap']['total_kg']} kg कुल"
            )
        with f3:
            st.metric(
                label="पोटाश MOP (50 kg)" if lang == "hi" else "MOP Potash (50 kg)",
                value=f"{fert['mop']['bags_50kg']} बोरियां",
                delta=f"{fert['mop']['total_kg']} kg कुल"
            )
        with f4:
            st.metric(
                label=fert['micronutrients']['name'],
                value=f"{fert['micronutrients']['dosage_kg']} kg",
                delta="सूक्ष्म पोषक तत्व" if lang == "hi" else "Micronutrient"
            )

        # Stage Application Schedule
        st.markdown(f"#### 📅 " + ("खाद डालने का सही समय एवं विधि (Schedule)" if lang == "hi" else "Nutrient Application Schedule"))

        urea_app = fert['urea']['application_hi'] if lang == "hi" else fert['urea']['application']
        dap_app = fert['dap']['application_hi'] if lang == "hi" else fert['dap']['application']
        micro_tip = fert['micronutrients']['tip_hi'] if lang == "hi" else fert['micronutrients']['tip_en']

        st.markdown(f"""
        <div style="background-color: #f0fdf4; border: 1.5px solid #86efac; border-left: 6px solid #16a34a; border-radius: 12px; padding: 16px 20px; margin-bottom: 14px;">
            <b style="color:#166534; font-size:16px;">1. बुवाई के समय (Basal Dose):</b>
            <p style="margin: 6px 0 0 0; color:#1e293b; font-size:15px; line-height:1.5; font-weight:500;">{dap_app} और संपूर्ण पोटाश (MOP) डालें।</p>
        </div>
        <div style="background-color: #eff6ff; border: 1.5px solid #bfdbfe; border-left: 6px solid #2563eb; border-radius: 12px; padding: 16px 20px; margin-bottom: 14px;">
            <b style="color:#1e40af; font-size:16px;">2. यूरिया टॉप ड्रेसिंग (Top Dressing):</b>
            <p style="margin: 6px 0 0 0; color:#1e293b; font-size:15px; line-height:1.5; font-weight:500;">{urea_app}</p>
        </div>
        <div style="background-color: #fffbeb; border: 1.5px solid #fde68a; border-left: 6px solid #f59e0b; border-radius: 12px; padding: 16px 20px; margin-bottom: 14px;">
            <b style="color:#92400e; font-size:16px;">3. सूक्ष्म पोषक तत्व सावधानी:</b>
            <p style="margin: 6px 0 0 0; color:#1e293b; font-size:15px; line-height:1.5; font-weight:500;">{micro_tip}</p>
        </div>
        """, unsafe_allow_html=True)

        # Organic Amendments
        st.markdown(f"#### 🌿 " + ("जैविक विकल्प एवं मृदा संवर्धन" if lang == "hi" else "Organic Soil Amendments"))
        org = fert["organic_plan"]
        st.info(
            f"• **वर्मीकम्पोस्ट (केंचुआ खाद):** {org['vermicompost_qtl']} क्विंटल\n"
            f"• **नीम खली (Neem Cake):** {org['neem_cake_kg']} kg (दीमक व सूत्रकृमि नियंत्रण)\n"
            f"• **जैव उर्वरक:** {org['biofertilizer_hi'] if lang=='hi' else org['biofertilizer']}"
        )
