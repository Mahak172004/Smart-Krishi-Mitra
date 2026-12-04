"""
Weather Advisory Component for Smart Krishi Mitra
"""
import streamlit as st
import requests
from ..translations import t
from backend.mock_data import DISTRICT_WEATHER
from backend.advisory_engine import analyze_spray_condition

API_URL = "http://127.0.0.1:8000"

def get_weather_data(district: str):
    try:
        res = requests.get(f"{API_URL}/api/weather/{district}", timeout=2)
        if res.status_code == 200:
            return res.json()["weather"], res.json()["spray_evaluation"]
    except Exception:
        pass
    
    # Direct local fallback
    data = DISTRICT_WEATHER.get(district, DISTRICT_WEATHER["Indore"])
    eval_spray = analyze_spray_condition(data["temp"], data["humidity"], data["wind_speed"], data["rainfall_prob"])
    return data, eval_spray

def render_weather_view(lang: str = "hi"):
    st.subheader(f"⛅ {t('nav_weather', lang)}")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        district_list = list(DISTRICT_WEATHER.keys())
        selected_district = st.selectbox(
            f"📍 {t('select_district', lang)}",
            district_list,
            index=0
        )
    with col2:
        st.info("🔄 " + ("लाइव वेदर स्टेशन डेटा (Agri-IMD)" if lang == "hi" else "Live Weather Station Data (Agri-IMD)"))

    weather, spray_eval = get_weather_data(selected_district)

    # Weather Highlights Banner - Clean modern blue card with ultra-high contrast
    cond_text = weather["condition_hi"] if lang == "hi" else weather["condition"]
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #1e40af 0%, #2563eb 100%); border: 2px solid #60a5fa; padding: 22px 26px; border-radius: 14px; color: #ffffff !important; margin-bottom: 20px; box-shadow: 0 4px 10px rgba(37,99,235,0.2);">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
            <div>
                <h2 style="margin:0; color:#ffffff !important; font-size: 28px; font-weight: 800;">{selected_district}, {weather['state']}</h2>
                <p style="margin: 6px 0 0 0; font-size: 18px; color: #dbeafe !important; font-weight: 600;">{cond_text}</p>
            </div>
            <div style="text-align: right;">
                <h1 style="margin:0; font-size: 46px; font-weight: 900; color: #ffffff !important;">{weather['temp']}°C</h1>
                <small style="color: #bfdbfe !important; font-weight: 600; font-size: 14px;">Min: {weather['temp_min']}°C | Max: {weather['temp_max']}°C</small>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # 4 Quick Metrics
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric(label=f"💧 {t('humidity', lang)}", value=f"{weather['humidity']}%")
    with m2:
        st.metric(label=f"🌧️ {t('rainfall_prob', lang)}", value=f"{weather['rainfall_prob']}%")
    with m3:
        st.metric(label=f"💨 {t('wind_speed', lang)}", value=f"{weather['wind_speed']} km/h")
    with m4:
        st.metric(label="🌱 " + ("मिट्टी की नमी" if lang == "hi" else "Soil Moisture"), value=weather['soil_moisture'])

    st.markdown("---")

    # Smart Agricultural Advisory Banner - High-contrast light cards
    st.markdown(f"### 🚜 " + ("कृषि मौसम परामर्श" if lang == "hi" else "Farm Action Advisory"))
    
    status_border = "#16a34a" if spray_eval["color"] == "green" else ("#ea580c" if spray_eval["color"] == "orange" else "#dc2626")
    status_bg = "#f0fdf4" if spray_eval["color"] == "green" else ("#fff7ed" if spray_eval["color"] == "orange" else "#fef2f2")
    status_tag_color = "#15803d" if spray_eval["color"] == "green" else ("#c2410c" if spray_eval["color"] == "orange" else "#b91c1c")
    
    spray_msg = weather['spray_advisory_hi'] if lang == "hi" else weather['spray_advisory']
    irrig_msg = weather['irrigation_advisory_hi'] if lang == "hi" else weather['irrigation_advisory']
    best_time = spray_eval['best_time_hi'] if lang == "hi" else spray_eval['best_time_en']

    c_adv1, c_adv2 = st.columns(2)
    with c_adv1:
        st.markdown(f"""
        <div style="background-color: {status_bg}; border: 1.5px solid {status_border}; border-left: 6px solid {status_border}; padding: 18px 20px; border-radius: 12px; box-shadow: 0 2px 6px rgba(0,0,0,0.04);">
            <h4 style="margin: 0 0 10px 0; color: #0f172a; font-size:17px; font-weight:800;">🎯 {t('spray_status', lang)}: <span style="color:{status_tag_color}; font-weight:900;">{spray_eval['status']}</span></h4>
            <p style="margin: 0; color: #334155; font-size:15px; line-height:1.5; font-weight:500;">{spray_msg}</p>
            <p style="margin: 10px 0 0 0; font-size: 14px; color: #475569;"><b>⏰ {'उपयुक्त समय' if lang == 'hi' else 'Optimal Time Window'}:</b> <span style="color:#0f172a; font-weight:700;">{best_time}</span></p>
        </div>
        """, unsafe_allow_html=True)

    with c_adv2:
        st.markdown(f"""
        <div style="background-color: #f0f9ff; border: 1.5px solid #bae6fd; border-left: 6px solid #0284c7; padding: 18px 20px; border-radius: 12px; box-shadow: 0 2px 6px rgba(0,0,0,0.04);">
            <h4 style="margin: 0 0 10px 0; color: #0f172a; font-size:17px; font-weight:800;">💦 {t('irrigation_advice', lang)}</h4>
            <p style="margin: 0; color: #334155; font-size:15px; line-height:1.5; font-weight:500;">{irrig_msg}</p>
            <p style="margin: 10px 0 0 0; font-size: 14px; color: #475569;"><b>💡 {'परामर्श' if lang == 'hi' else 'Tip'}:</b> <span style="color:#0f172a; font-weight:700;">{'अनावश्यक पानी न दें, जल संरक्षण करें।' if lang == 'hi' else 'Conserve groundwater; follow crop-stage timing.'}</span></p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # 5-Day Weather Forecast - High contrast cards
    st.markdown(f"### 📅 " + ("अगले 5 दिनों का पूर्वानुमान" if lang == "hi" else "5-Day Weather Forecast"))
    
    cols = st.columns(len(weather["forecast"]))
    for idx, day_info in enumerate(weather["forecast"]):
        with cols[idx]:
            day_title = day_info["day_hi"] if lang == "hi" else day_info["day"]
            st.markdown(f"""
            <div style="background-color: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 12px; padding: 14px; text-align: center; box-shadow: 0 2px 6px rgba(0,0,0,0.04);">
                <b style="color: #0f172a; font-size: 16px; font-weight:800;">{day_title}</b>
                <div style="font-size: 28px; margin: 8px 0;">🌤️</div>
                <div style="font-weight: 800; color: #0284c7; font-size: 16px;">{day_info['temp']}</div>
                <div style="color: #475569; font-size: 13px; margin-top: 4px; font-weight:600;">{day_info['condition']}</div>
                <div style="color: #16a34a; font-size: 13px; margin-top: 4px; font-weight:700;">🌧️ {day_info['rain']}</div>
            </div>
            """, unsafe_allow_html=True)
