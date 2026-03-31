import streamlit as st

st.set_page_config(page_title="Lakta Global PRO", layout="wide")

# ستايل الموقع (عربي + ألوان تيمو)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;700&display=swap');
    html, body, [class*="css"] { font-family: 'Cairo', sans-serif; text-align: right; direction: rtl; }
    .header-text { color: #ff4700; font-size: 2.5rem; font-weight: bold; text-align: center; }
    .stButton>button { background-color: #ff4700; color: white; border-radius: 10px; width: 100%; border: none; }
    </style>
    """, unsafe_allow_html=True)

st.markdown("<div class='header-text'>Lakta Global PRO</div>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center;'>تسوق عالمياً.. وادفع بالدينار (السكوار) 🌍</h3>", unsafe_allow_html=True)

# شريط البحث والعملة
col_curr, col_search = st.columns([1, 3])
with col_curr:
    currency = st.selectbox("العملة", ["DZD (السكوار)", "USD ($)", "EUR (€)"])
    rate = 242.0 if "DZD" in currency else 1.0

with col_search:
    st.text_input("", placeholder="ابحث عن منتجات AliExpress أو Amazon هنا...")

st.write("---")
st.info("مرحباً بك يا Chef! المنصة الآن لايف وبدأت العمل.")
