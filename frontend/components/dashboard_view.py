"""
Dashboard Overview Component for Smart Krishi Mitra
"""
import streamlit as st
import requests
from ..translations import t
from backend.mock_data import DISTRICT_WEATHER, MANDI_DATA

API_URL = "http://127.0.0.1:8000"

def render_dashboard_view(lang: str = "hi"):
    # Hero Welcome Banner with High-Contrast Dark Text & Clear Legibility
    sub_title = (
        "मौसम, मंडी भाव, मिट्टी अनुरूप फसल चयन, AI कीट पहचान और सरकारी योजनाओं का एकीकृत किसान मंच"
        if lang == "hi" else
        "Integrated farmer advisory platform for Weather, Mandi Prices, Crop Guidance, AI Pest Detection & Schemes"
    )
    
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #dcfce7 0%, #bbf7d0 100%); border: 2px solid #86efac; padding: 24px; border-radius: 14px; color: #0f172a; margin-bottom: 24px; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);">
        <h1 style="margin:0; font-size: 32px; color: #14532d; font-weight: 800;">🌱 {t('app_title', lang)}</h1>
        <p style="margin: 8px 0 16px 0; font-size: 16px; color: #166534; font-weight: 500;">{sub_title}</p>
        <div style="display: flex; gap: 12px; flex-wrap: wrap;">
            <span style="background: #ffffff; color: #14532d; border: 1px solid #86efac; padding: 6px 14px; border-radius: 20px; font-size: 13px; font-weight: 600;">👨‍🌾 86% लघु व सीमांत किसानों को समर्पित</span>
            <span style="background: #ffffff; color: #14532d; border: 1px solid #86efac; padding: 6px 14px; border-radius: 20px; font-size: 13px; font-weight: 600;">🇮🇳 आत्मनिर्भर कृषि मिशन</span>
            <span style="background: #ffffff; color: #14532d; border: 1px solid #86efac; padding: 6px 14px; border-radius: 20px; font-size: 13px; font-weight: 600;">🎙️ आवाज और चैट सहायता</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Key Snapshot Metrics
    indore_w = DISTRICT_WEATHER["Indore"]
    top_mandi = MANDI_DATA[0]

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.metric(
            label="⛅ " + ("इंदौर का मौसम" if lang == "hi" else "Indore Weather"),
            value=f"{indore_w['temp']}°C",
            delta=indore_w['condition_hi'] if lang == "hi" else indore_w['condition']
        )
    with k2:
        st.metric(
            label="🌧️ " + ("बारिश की संभावना" if lang == "hi" else "Rain Probability"),
            value=f"{indore_w['rainfall_prob']}%",
            delta="छिड़काव हेतु अनुकूल" if lang == "hi" else "Favorable for Spray"
        )
    with k3:
        st.metric(
            label="📈 " + ("सोयाबीन मंडी भाव" if lang == "hi" else "Soybean Mandi Price"),
            value=f"₹{top_mandi['modal_price']}",
            delta=f"+{top_mandi['change_pct']}% (इंदौर)"
        )
    with k4:
        st.metric(
            label="🎯 " + ("अनुमानित उपज वृद्धि" if lang == "hi" else "Yield Impact"),
            value="+20-30%",
            delta="15-20% लागत में बचत" if lang == "hi" else "15-20% Input Savings"
        )

    st.markdown("---")

    # Quick Feature Launchers / Action Tiles
    st.markdown(f"### 🚀 " + ("प्रमुख सुविधाएं (Quick Navigation)" if lang == "hi" else "Key Platform Features"))

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"""
        <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 18px; box-shadow: 0 1px 3px rgba(0,0,0,0.05); height: 100%;">
            <div style="font-size: 32px; margin-bottom: 8px;">⛅</div>
            <h4 style="margin: 0 0 8px 0; color: #0284c7;">{t('nav_weather', lang)}</h4>
            <p style="margin: 0; color: #64748b; font-size: 13px;">
                {'तापमान, हवा की गति, बारिश की संभावना और कीटनाशक छिड़काव की सटीक सलाह।' if lang == 'hi' else 'Accurate local forecasts, rain probability and spray suitability guidance.'}
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 18px; box-shadow: 0 1px 3px rgba(0,0,0,0.05); height: 100%;">
            <div style="font-size: 32px; margin-bottom: 8px;">📊</div>
            <h4 style="margin: 0 0 8px 0; color: #16a34a;">{t('nav_mandi', lang)}</h4>
            <p style="margin: 0; color: #64748b; font-size: 13px;">
                {'मध्य प्रदेश, पंजाब, महाराष्ट्र और राजस्थान की मंडियों के दैनिक व लाइव भाव।' if lang == 'hi' else 'Daily APMC mandi prices and price trends to sell produce at the right time.'}
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 18px; box-shadow: 0 1px 3px rgba(0,0,0,0.05); height: 100%;">
            <div style="font-size: 32px; margin-bottom: 8px;">🔍</div>
            <h4 style="margin: 0 0 8px 0; color: #9333ea;">{t('nav_pest_detection', lang)}</h4>
            <p style="margin: 0; color: #64748b; font-size: 13px;">
                {'पत्ती की फोटो अपलोड करें और तुरंत रोग पहचान कर जैविक व रासायनिक इलाज पाएं।' if lang == 'hi' else 'Diagnose leaf diseases from photos instantly with AI and get dual treatments.'}
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    c4, c5, c6 = st.columns(3)
    with c4:
        st.markdown(f"""
        <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 18px; box-shadow: 0 1px 3px rgba(0,0,0,0.05); height: 100%;">
            <div style="font-size: 32px; margin-bottom: 8px;">🌱</div>
            <h4 style="margin: 0 0 8px 0; color: #d97706;">{t('nav_crop_advisory', lang)}</h4>
            <p style="margin: 0; color: #64748b; font-size: 13px;">
                {'मिट्टी के अनुसार उपयुक्त फसलें, बीज किस्में और एकड़ अनुसार यूरिया/डीएपी कैलकुलेटर।' if lang == 'hi' else 'Soil-season crop matching and precision fertilizer calculator per acre.'}
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c5:
        st.markdown(f"""
        <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 18px; box-shadow: 0 1px 3px rgba(0,0,0,0.05); height: 100%;">
            <div style="font-size: 32px; margin-bottom: 8px;">🎙️</div>
            <h4 style="margin: 0 0 8px 0; color: #e11d48;">{t('nav_chatbot', lang)}</h4>
            <p style="margin: 0; color: #64748b; font-size: 13px;">
                {'हिंदी व अंग्रेजी में बोलकर या लिखकर सवाल पूछें और आवाज में जवाब सुनें।' if lang == 'hi' else 'Voice & text AI chatbot specifically designed for rural farmers.'}
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c6:
        st.markdown(f"""
        <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 18px; box-shadow: 0 1px 3px rgba(0,0,0,0.05); height: 100%;">
            <div style="font-size: 32px; margin-bottom: 8px;">🏛️</div>
            <h4 style="margin: 0 0 8px 0; color: #0d9488;">{t('nav_schemes', lang)}</h4>
            <p style="margin: 0; color: #64748b; font-size: 13px;">
                {'PM-KISAN, फसल बीमा और KCC योजनाओं के लाभ व आवेदन की संपूर्ण जानकारी।' if lang == 'hi' else 'Direct financial schemes, crop insurance, and subsidized KCC credit.'}
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Project Credits & Academic Presentation Banner
    st.markdown(f"""
    <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 12px; padding: 18px 24px; margin-top: 10px;">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap;">
            <div>
                <b style="color:#0f172a; font-size:15px;">🎓 Smart Krishi Mitra - Major Project</b>
                <p style="margin:4px 0 0 0; color:#475569; font-size:13px;">
                    <b>Supervisor:</b> Prof. Seema Patidar | <b>Presented by:</b> Mahak Patidar (EN23CS301576), Mahak Jain (EN23CS301574), Kushagra Sharma (EN23CS301548)
                </p>
            </div>
            <div style="color:#15803d; font-weight:600; font-size:13px;">
                ✨ 100% Python Architecture (FastAPI + Streamlit + AI)
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
