"""
Mandi Price Tracker Component for Smart Krishi Mitra
"""
import streamlit as st
import requests
from ..translations import t
from backend.mock_data import MANDI_DATA

API_URL = "http://127.0.0.1:8000"

def get_mandi_list(state: str, commodity: str):
    try:
        params = {}
        if state != "All":
            params["state"] = state
        if commodity != "All":
            params["commodity"] = commodity
        res = requests.get(f"{API_URL}/api/mandi", params=params, timeout=2)
        if res.status_code == 200:
            return res.json()["data"]
    except Exception:
        pass
    data = MANDI_DATA
    if state != "All":
        data = [m for m in data if state.lower() in m["state"].lower()]
    if commodity != "All":
        data = [m for m in data if commodity.lower() in m["commodity"].lower()]
    return data

def render_mandi_view(lang: str = "hi"):
    st.subheader(f"📊 {t('nav_mandi', lang)}")
    st.markdown(
        "🌾 **" +
        ("एगमार्कनेट (Agmarknet) एवं प्रमुख कृषि उपज मंडियों के दैनिक भाव" if lang == "hi"
         else "Daily Mandi Rates from Agmarknet & Major Regional APMC Markets") +
        "**"
    )

    col_f1, col_f2, col_f3 = st.columns([1.5, 1.5, 1])
    states = ["All", "Madhya Pradesh", "Punjab", "Maharashtra", "Rajasthan", "Uttar Pradesh", "Gujarat"]
    commodities = ["All", "Wheat", "Soybean", "Gram", "Mustard", "Cotton", "Onion", "Tomato", "Potato", "Groundnut"]

    with col_f1:
        sel_state = st.selectbox(f"🏛️ {t('filter_state', lang)}", states)
    with col_f2:
        sel_comm = st.selectbox(f"🌾 {t('filter_commodity', lang)}", commodities)
    with col_f3:
        st.write("")
        st.caption(f"📅 28 Oct 2026 | Live")

    records = get_mandi_list(sel_state, sel_comm)

    if records:
        highest_rate = max(records, key=lambda x: x["modal_price"])
        avg_rate = sum(r["modal_price"] for r in records) / len(records)
        m1, m2, m3 = st.columns(3)
        with m1:
            st.metric(label=("कुल सक्रिय मंडियां" if lang == "hi" else "Total Mandis Listed"), value=len(records))
        with m2:
            st.metric(
                label=("उच्चतम भाव" if lang == "hi" else "Top Price Today"),
                value=f"₹{highest_rate['modal_price']}",
                delta=f"{highest_rate['commodity']} ({highest_rate['market']})"
            )
        with m3:
            st.metric(label=("औसत मंडी भाव" if lang == "hi" else "Avg Market Rate"), value=f"₹{int(avg_rate)}/Qtl")

    st.markdown("---")

    for item in records:
        trend_icon = "📈" if item["trend"] == "up" else ("📉" if item["trend"] == "down" else "➖")
        trend_color = "#15803d" if item["trend"] == "up" else ("#dc2626" if item["trend"] == "down" else "#64748b")
        trend_sign = "+" if item["change_pct"] > 0 else ""

        msp_text = ""
        if item["msp"]:
            diff = item["modal_price"] - item["msp"]
            if diff >= 0:
                msp_text = f"<span style='background:#dcfce7; color:#15803d; padding:3px 10px; border-radius:12px; font-size:12px; font-weight:700;'>MSP से ₹{diff} ऊपर (+MSP ₹{item['msp']})</span>"
            else:
                msp_text = f"<span style='background:#fee2e2; color:#b91c1c; padding:3px 10px; border-radius:12px; font-size:12px; font-weight:700;'>MSP से ₹{abs(diff)} नीचे (MSP ₹{item['msp']})</span>"
        else:
            msp_text = "<span style='background:#f1f5f9; color:#475569; padding:3px 10px; border-radius:12px; font-size:12px;'>MSP लागू नहीं (सब्जी/फल)</span>"

        st.markdown(f"""
        <div style="background:#ffffff; border:1.5px solid #e2e8f0; border-left:5px solid #16a34a; border-radius:14px; padding:18px 22px; margin-bottom:14px; box-shadow:0 2px 8px rgba(0,0,0,0.06);">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px;">
                <div>
                    <h3 style="margin:0; color:#0f172a; font-size:20px; font-weight:800;">{item['commodity']} <small style="font-size:14px; color:#64748b; font-weight:500;">({item['variety']})</small></h3>
                    <p style="margin:6px 0 0 0; color:#334155; font-size:14px;">📍 <b>{item['market']}</b>, {item['district']} ({item['state']})</p>
                    <div style="margin-top:8px;">{msp_text}</div>
                </div>
                <div style="text-align:right;">
                    <div style="font-size:28px; font-weight:900; color:#0f172a;">₹{item['modal_price']} <span style="font-size:14px; font-weight:600; color:#64748b;">/ क्विंटल</span></div>
                    <div style="font-size:13px; color:#64748b; margin-top:2px;">रेंज: ₹{item['min_price']} – ₹{item['max_price']}</div>
                    <div style="font-size:14px; font-weight:800; color:{trend_color}; margin-top:4px;">{trend_icon} {trend_sign}{item['change_pct']}% {'बढ़त' if item['trend']=='up' else ('गिरावट' if item['trend']=='down' else 'स्थिर')}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
