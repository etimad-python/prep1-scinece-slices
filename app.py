# -*- coding: utf-8 -*-
"""
الملف الرئيسي لتشغيل منصة العلوم للصف الأول الإعدادي (Streamlit)
"""

import streamlit as st
from lesson1_data import LESSON1_TITLE, SLIDES

st.set_page_config(
    page_title="منصة العلوم - الصف الأول الإعدادي",
    page_icon="⚛️",
    layout="wide"
)

st.markdown("""
<style>
    @import url('https://googleapis.com');

    .stApp {
        background-color: #f8fafc !important;
        color: #0f172a !important;
    }

    html, body, [class*="css"] {
        font-family: 'Cairo', 'Segoe UI', Tahoma, Arial, sans-serif !important;
        direction: rtl;
        text-align: right;
    }

    p, li, div {
        font-size: 22px !important;
        line-height: 1.85 !important;
    }

    .main-banner {
        background: linear-gradient(135deg, #0f172a, #1d4ed8);
        color: #ffffff !important;
        padding: 22px 30px;
        border-radius: 16px;
        text-align: center !important;
        font-size: 34px !important;
        font-weight: 800;
        margin-bottom: 20px;
        box-shadow: 0 6px 18px rgba(29, 78, 216, 0.2);
    }

    .slide-header {
        background-color: #e0f2fe !important;
        color: #0369a1 !important;
        padding: 14px 24px;
        border-right: 8px solid #0284c7;
        border-radius: 12px;
        font-size: 27px !important;
        font-weight: 800;
        margin-bottom: 20px;
    }

    .card-green, .card-green * {
        background-color: #f0fdf4 !important;
        color: #14532d !important;
    }
    .card-green {
        border: 2px solid #86efac;
        border-right: 8px solid #16a34a;
        padding: 20px 24px;
        border-radius: 14px;
        margin-bottom: 18px;
    }

    .card-yellow, .card-yellow * {
        background-color: #fffbeb !important;
        color: #713f12 !important;
    }
    .card-yellow {
        border: 2px solid #fde047;
        border-right: 8px solid #eab308;
        padding: 20px 24px;
        border-radius: 14px;
        margin-bottom: 18px;
    }

    .card-red, .card-red * {
        background-color: #fef2f2 !important;
        color: #7f1d1d !important;
    }
    .card-red {
        border: 2px solid #fca5a5;
        border-right: 8px solid #dc2626;
        padding: 20px 24px;
        border-radius: 14px;
        margin-bottom: 18px;
    }

    .card-blue, .card-blue * {
        background-color: #eff6ff !important;
        color: #1e3a8a !important;
    }
    .card-blue {
        border: 2px solid #93c5fd;
        border-right: 8px solid #2563eb;
        padding: 20px 24px;
        border-radius: 14px;
        margin-bottom: 18px;
    }

    .card-title {
        font-size: 24px !important;
        font-weight: 800;
        margin-bottom: 10px;
    }

    .levels-banner {
        background-color: #ffffff !important;
        border: 2px dashed #0284c7;
        border-radius: 10px;
        padding: 12px;
        text-align: center !important;
        font-size: 26px !important;
        font-weight: 800;
        color: #0369a1 !important;
        margin-top: 12px;
    }

    table {
        width: 100%;
        border-collapse: collapse;
        margin: 18px 0;
        font-size: 22px !important;
        text-align: center !important;
        background-color: #ffffff !important;
    }
    th {
        background-color: #1e3a8a !important;
        color: #ffffff !important;
        padding: 14px !important;
        font-size: 23px !important;
        text-align: center !important;
    }
    td, td span, td b {
        padding: 14px !important;
        border: 1px solid #cbd5e1 !important;
        font-weight: 800 !important;
        text-align: center !important;
        color: #0f172a !important;
        background-color: #ffffff !important;
    }
    tr:nth-child(even) td, tr:nth-child(even) td span, tr:nth-child(even) td b {
        background-color: #e2e8f0 !important;
        color: #0f172a !important;
    }

    div.stButton > button {
        font-size: 22px !important;
        font-weight: 700 !important;
        padding: 12px 20px !important;
        border-radius: 12px !important;
    }
</style>
""", unsafe_allow_html=True)

if "current_slide" not in st.session_state:
    st.session_state.current_slide = 0

total_slides = len(SLIDES)

with st.sidebar:
    st.markdown("### 📑 فهرس شرائح الدرس")
    slide_titles = [s["title"] for s in SLIDES]
    selected_title = st.radio(
        "اختر الشريحة للانتقال السريع:",
        slide_titles,
        index=st.session_state.current_slide
    )
    st.session_state.current_slide = slide_titles.index(selected_title)

st.markdown(f'<div class="main-banner">⚛️ {LESSON1_TITLE}</div>', unsafe_allow_html=True)

progress_value = (st.session_state.current_slide + 1) / total_slides
st.progress(progress_value)

active_slide = SLIDES[st.session_state.current_slide]
st.markdown(f'<div class="slide-header">{active_slide["title"]}</div>', unsafe_allow_html=True)
st.markdown(active_slide["html"], unsafe_allow_html=True)

st.markdown("---")

col_prev, col_counter, col_next = st.columns([1.2, 1.6, 1.2])

with col_prev:
    if st.button("⬅️ الشريحة السابقة", use_container_width=True, disabled=(st.session_state.current_slide == 0)):
        st.session_state.current_slide -= 1
        st.rerun()

with col_counter:
    st.markdown(
        f"<div style='text-align:center; font-size:23px; font-weight:800; color:#1e3a8a; padding-top:8px;'>"
        f"الشريحة {st.session_state.current_slide + 1} من {total_slides}"
        f"</div>",
        unsafe_allow_html=True
    )

with col_next:
    if st.button("الشريحة التالية ➡️", use_container_width=True, disabled=(st.session_state.current_slide == total_slides - 1)):
        st.session_state.current_slide += 1
        st.rerun()
