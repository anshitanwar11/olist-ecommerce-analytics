import streamlit as st
from src import theme
from src.auth import require_login

CSS = """<style>
*{text-shadow:none!important;box-shadow:none!important}
.hero2{background:linear-gradient(100deg,#1B2A6B,#4F46C8);border-radius:18px;padding:30px 34px;margin-bottom:20px}
.hero2 h1{color:#fff!important;margin:0;padding:0;font-size:2.3rem}
.hero2 p{color:#fff!important;margin:10px 0 0;font-size:1.1rem}
.tile{border-radius:16px;padding:18px 20px;border:2px solid var(--c);border-top-width:8px;background:#fff;min-height:200px;margin-bottom:14px}
.tile .big{color:var(--c);font-size:2rem;font-weight:800;line-height:1.2;margin:6px 0}
.tile .h{color:#14204F;font-size:1.12rem;font-weight:700}
.tile .t{color:#263159;font-size:.98rem;line-height:1.45}
.sec{color:#14204F;font-size:1.5rem;font-weight:800;border-left:7px solid #4F46C8;padding-left:12px;margin:18px 0 14px}
[data-testid="stMetricValue"],[data-testid="stMetricLabel"] p{color:#14204F!important;white-space:normal}
[data-testid="stBaseButton-primary"],[data-testid="stBaseButton-primaryFormSubmit"]{background:#3F37B5!important;border:0!important;min-height:46px}
[data-testid="stBaseButton-primary"] p,[data-testid="stBaseButton-primaryFormSubmit"] p{color:#fff!important;font-weight:700}
.stMainBlockContainer,[data-testid="stMainBlockContainer"]{padding-top:4rem!important}
.kpi-v{white-space:nowrap;font-size:1.55rem!important}
[data-testid="stMultiSelect"] *{font-size:.82rem!important}
[data-testid="stSidebarNav"] li:first-child a span{font-size:0}
[data-testid="stSidebarNav"] li:first-child a span::after{content:"Home";font-size:.95rem}
.block-container{padding-top:3.8rem!important}
[data-testid="stHeader"]{background:transparent}
.kpi-v{font-size:1.55rem!important;white-space:nowrap}
.kpi,[class*="st-key-card_"]{border:1px solid #CFD8F3!important}
[data-testid="stMetric"]{background:#fff;border:1px solid #CFD8F3;border-top:5px solid #4F46C8;border-radius:12px;padding:12px 14px}
/* readable even if the host uses the dark theme */
:root{color-scheme:light}
.stApp,[data-testid="stAppViewContainer"]{background:#F6F8FF!important;color:#14204F}
[data-testid="stSidebarNav"]{display:none}
section[data-testid="stSidebar"]{background:#E4EBFB!important}
section[data-testid="stSidebar"] *{color:#14204F!important}
[data-testid="stMain"] :is([data-testid="stWidgetLabel"] *,[data-testid="stMarkdownContainer"] :is(p,li,strong),h1,h2,h3){color:#14204F}
.hero2 :is(h1,p){color:#fff!important}
[data-baseweb="input"],[data-baseweb="input"] *,[data-baseweb="select"] div,[data-testid="stNumberInput"] button,[data-testid="stTextInput"] input{background-color:#fff!important;color:#14204F!important;-webkit-text-fill-color:#14204F}
[data-baseweb="popover"] :is(ul,li){background:#fff!important;color:#14204F!important}
[data-testid="stBaseButton-secondary"],[data-testid="stBaseButton-secondaryFormSubmit"]{background:#fff!important;border:1px solid #4F46C8!important}
[data-testid="stBaseButton-secondary"] *{color:#14204F!important}
[data-testid="stBaseButton-primary"] p,[data-testid="stBaseButton-primaryFormSubmit"] p{color:#fff!important}
</style>"""

def setup(title):
    st.set_page_config(page_title=f"{title} | Olist", layout="wide")
    require_login()
    theme.apply_theme()
    st.markdown(CSS, unsafe_allow_html=True)

def hero(title, text):
    st.markdown(f'<div class="hero2"><h1>{title}</h1><p>{text}</p></div>', unsafe_allow_html=True)

def section(title):
    st.markdown(f'<div class="sec">{title}</div>', unsafe_allow_html=True)

COLORS = ["#3F37B5", "#B0246B", "#0B6E8A", "#A34A00", "#1B6B3A", "#6B2FA0"]

def tiles(items, n=3):
    """items: (icon name, big text, heading, description)"""
    for i in range(0, len(items), n):
        for j, (col, (ic, big, h, t)) in enumerate(zip(st.columns(n), items[i:i + n])):
            c = COLORS[(i + j) % len(COLORS)]
            col.markdown(f'<div class="tile" style="--c:{c}">{theme.icon(ic, c, 30)}<div class="big">{big}</div>'
                         f'<div class="h">{h}</div><div class="t">{t}</div></div>', unsafe_allow_html=True)
