"""
Smart Krishi Mitra - Main Streamlit Application
AI-Powered Smart Advisory for Farmers
"""
import streamlit as st
import os
import sys

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from frontend.translations import t
from frontend.components.dashboard_view import render_dashboard_view
from frontend.components.weather_view import render_weather_view
from frontend.components.mandi_view import render_mandi_view
from frontend.components.crop_advisory import render_crop_advisory
from frontend.components.pest_detection import render_pest_detection
from frontend.components.chatbot_view import render_chatbot_view
from frontend.components.schemes_view import render_schemes_view

# Configure Streamlit page
st.set_page_config(
    page_title="Smart Krishi Mitra - AI Farming Advisory",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Global CSS - High Contrast Professional Agricultural Theme
st.markdown("""
<style>
    /* =========================================================
       GLOBAL THEME SYSTEM:
       - Dark backgrounds -> Light / White text (#FFFFFF / #F1F5F9)
       - Light backgrounds -> Dark / Navy text (#0F172A / #334155)
       ========================================================= */

    /* Base application background (Light) */
    .stApp {
        background-color: #f8fafc;
        color: #0f172a;
    }

    /* Headings on light background */
    h1, h2, h3, h4, h5, h6 {
        color: #0f172a !important;
    }

    /* Body text on light background */
    p, span, label {
        color: #334155;
    }

    /* Sidebar (White background -> Dark text) */
    section[data-testid="stSidebar"] {
        background-color: #ffffff !important;
        border-right: 1px solid #e2e8f0;
    }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] h4,
    section[data-testid="stSidebar"] b,
    section[data-testid="stSidebar"] strong,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] div[data-testid="stMarkdownContainer"] p {
        color: #0f172a !important;
        font-weight: 600;
    }
    section[data-testid="stSidebar"] small {
        color: #64748b !important;
    }

    /* Metric cards (White background -> Dark bold text) */
    div[data-testid="stMetric"] {
        background-color: #ffffff !important;
        border: 1.5px solid #cbd5e1 !important;
        padding: 14px 18px;
        border-radius: 12px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    }
    div[data-testid="stMetricValue"] {
        font-weight: 900 !important;
        color: #0f172a !important;
    }
    div[data-testid="stMetricLabel"] p {
        color: #334155 !important;
        font-weight: 700 !important;
        font-size: 14px !important;
    }

    /* Buttons: Primary (Dark green -> Light white text) */
    div.stButton > button[kind="primary"],
    div.stButton > button[data-testid="baseButton-primary"] {
        background-color: #15803d !important;
        color: #ffffff !important;
        border: 1px solid #166534 !important;
        font-weight: 700 !important;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #166534 !important;
    }

    /* Buttons: Secondary (White -> Dark text) */
    div.stButton > button[kind="secondary"],
    div.stButton > button[data-testid="baseButton-secondary"] {
        background-color: #ffffff !important;
        color: #0f172a !important;
        border: 1.5px solid #cbd5e1 !important;
        font-weight: 600 !important;
    }
    div.stButton > button[kind="secondary"]:hover {
        background-color: #f1f5f9 !important;
        border-color: #94a3b8 !important;
    }

    /* Link Buttons */
    .stLinkButton > a {
        background-color: #ffffff !important;
        color: #15803d !important;
        border: 1.5px solid #16a34a !important;
        font-weight: 700 !important;
        border-radius: 8px !important;
    }
    .stLinkButton > a:hover {
        background-color: #f0fdf4 !important;
    }

    /* Native containers with border (White -> Dark text) */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #ffffff !important;
        border: 1.5px solid #cbd5e1 !important;
        border-radius: 12px !important;
    }
    div[data-testid="stVerticalBlockBorderWrapper"] p,
    div[data-testid="stVerticalBlockBorderWrapper"] span,
    div[data-testid="stVerticalBlockBorderWrapper"] b,
    div[data-testid="stVerticalBlockBorderWrapper"] div {
        color: #0f172a;
    }

    /* Expanders */
    div[data-testid="stExpander"] {
        background-color: #ffffff !important;
        border: 1.5px solid #cbd5e1 !important;
        border-radius: 10px !important;
    }
    div[data-testid="stExpander"] details summary span {
        color: #0f172a !important;
        font-weight: 700 !important;
    }

    /* Tabs */
    button[data-baseweb="tab"] {
        color: #334155 !important;
        font-weight: 600 !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        color: #15803d !important;
        font-weight: 800 !important;
    }

    /* -------------------------------------------------------------
       RULE FOR DARK BACKGROUND CARDS -> FORCE PURE LIGHT TEXT
       Matches any container with dark backgrounds (navy, blue, dark slate)
       ------------------------------------------------------------- */
    div[style*="background: linear-gradient(135deg, #1e40af"],
    div[style*="background: linear-gradient(135deg, #1e3a8a"],
    div[style*="background: linear-gradient(135deg, #1e293b"],
    div[style*="background: linear-gradient(135deg, #0f172a"],
    div[style*="background-color: #1e293b"],
    div[style*="background-color: #0f172a"],
    div[style*="background-color: #111827"] {
        color: #ffffff !important;
    }
    div[style*="background: linear-gradient(135deg, #1e40af"] *,
    div[style*="background: linear-gradient(135deg, #1e3a8a"] *,
    div[style*="background: linear-gradient(135deg, #1e293b"] *,
    div[style*="background: linear-gradient(135deg, #0f172a"] *,
    div[style*="background-color: #1e293b"] *,
    div[style*="background-color: #0f172a"] *,
    div[style*="background-color: #111827"] * {
        color: #ffffff !important;
    }

    /* -------------------------------------------------------------
       RULE FOR LIGHT BACKGROUND CARDS -> FORCE PURE DARK TEXT
       Matches white, light grey, light green, light blue, light orange
       ------------------------------------------------------------- */
    div[style*="background: #ffffff"],
    div[style*="background-color: #ffffff"],
    div[style*="background: #f8fafc"],
    div[style*="background-color: #f8fafc"],
    div[style*="background-color: #f0fdf4"],
    div[style*="background-color: #f0f9ff"],
    div[style*="background-color: #eff6ff"],
    div[style*="background-color: #fff7ed"],
    div[style*="background-color: #fffbeb"] {
        color: #0f172a !important;
    }
    div[style*="background: #ffffff"] p,
    div[style*="background-color: #ffffff"] p,
    div[style*="background: #f8fafc"] p,
    div[style*="background-color: #f8fafc"] p,
    div[style*="background-color: #f0fdf4"] p,
    div[style*="background-color: #f0f9ff"] p,
    div[style*="background-color: #eff6ff"] p,
    div[style*="background-color: #fff7ed"] p,
    div[style*="background-color: #fffbeb"] p {
        color: #334155 !important;
    }
    div[style*="background: #ffffff"] h1, div[style*="background: #ffffff"] h2, div[style*="background: #ffffff"] h3, div[style*="background: #ffffff"] h4,
    div[style*="background-color: #ffffff"] h1, div[style*="background-color: #ffffff"] h2, div[style*="background-color: #ffffff"] h3, div[style*="background-color: #ffffff"] h4 {
        color: #0f172a !important;
    }

    /* Green banner */
    div[style*="background: linear-gradient(135deg, #dcfce7"] {
        color: #14532d !important;
    }
    div[style*="background: linear-gradient(135deg, #dcfce7"] h1,
    div[style*="background: linear-gradient(135deg, #dcfce7"] p,
    div[style*="background: linear-gradient(135deg, #dcfce7"] span {
        color: #14532d !important;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar: Language & Navigation
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 10px 0 16px 0;">
        <span style="font-size: 42px;">🌾</span>
        <h2 style="margin: 4px 0 0 0; color: #15803d; font-size: 22px;">Smart Krishi Mitra</h2>
        <small style="color: #64748b;">AI Advisory for Farmers</small>
    </div>
    """, unsafe_allow_html=True)

    # Language Switcher
    lang_choice = st.radio(
        "🌐 Language / भाषा:",
        ["हिंदी (Hindi)", "English"],
        index=0,
        horizontal=True
    )
    current_lang = "hi" if "हिंदी" in lang_choice else "en"

    st.markdown("---")

    # Main Navigation Radio in Sidebar
    nav_options = [
        t("nav_dashboard", current_lang),
        t("nav_weather", current_lang),
        t("nav_mandi", current_lang),
        t("nav_crop_advisory", current_lang),
        t("nav_pest_detection", current_lang),
        t("nav_chatbot", current_lang),
        t("nav_schemes", current_lang)
    ]

    if "active_nav" not in st.session_state:
        st.session_state.active_nav = nav_options[0]
    elif st.session_state.active_nav not in nav_options:
        st.session_state.active_nav = nav_options[0]

    selected_nav = st.radio(
        "📌 " + ("सुविधा चुनें (Sidebar Navigation)" if current_lang == "hi" else "Select Feature"),
        nav_options,
        index=nav_options.index(st.session_state.active_nav),
        key="sidebar_nav"
    )
    st.session_state.active_nav = selected_nav

    st.markdown("---")

    # Sidebar Helpline & Academic Info
    st.markdown(f"""
    <div style="background-color: #f1f5f9; padding: 12px 14px; border-radius: 10px; font-size: 13px;">
        <b style="color: #0f172a;">📞 {'किसान कॉल सेंटर' if current_lang=='hi' else 'Kisan Call Centre'}:</b>
        <div style="font-size: 15px; font-weight: bold; color: #15803d; margin: 4px 0;">1800-180-1551</div>
        <small style="color: #64748b;">(टोल-फ्री 24x7 सेवा)</small>
        <hr style="margin: 8px 0; border: none; border-top: 1px solid #cbd5e1;">
        <small style="color: #475569;">
            <b>Supervisor:</b> Prof. Seema Patidar<br>
            <b>College:</b> Major Project 2026
        </small>
    </div>
    """, unsafe_allow_html=True)

# Top Horizontal Navigation Tabs Bar
st.markdown("##### 🧭 " + ("त्वरित नेविगेशन बार (Top Navigation Bar)" if current_lang == "hi" else "Quick Navigation Bar"))
top_nav_cols = st.columns(len(nav_options))
for idx, opt in enumerate(nav_options):
    with top_nav_cols[idx]:
        is_selected = (st.session_state.active_nav == opt)
        btn_type = "primary" if is_selected else "secondary"
        if st.button(opt, key=f"top_nav_btn_{idx}", type=btn_type, use_container_width=True):
            st.session_state.active_nav = opt
            st.rerun()

st.markdown("<div style='margin-bottom: 16px;'></div>", unsafe_allow_html=True)

# Render Corresponding View
active_page = st.session_state.active_nav
if active_page == t("nav_dashboard", current_lang):
    render_dashboard_view(current_lang)
elif active_page == t("nav_weather", current_lang):
    render_weather_view(current_lang)
elif active_page == t("nav_mandi", current_lang):
    render_mandi_view(current_lang)
elif active_page == t("nav_crop_advisory", current_lang):
    render_crop_advisory(current_lang)
elif active_page == t("nav_pest_detection", current_lang):
    render_pest_detection(current_lang)
elif active_page == t("nav_chatbot", current_lang):
    render_chatbot_view(current_lang)
elif active_page == t("nav_schemes", current_lang):
    render_schemes_view(current_lang)
