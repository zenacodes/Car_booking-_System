import streamlit as st
import pandas as pd

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Dicksound  Workshop Dashboard",
    page_icon="🚗",
    layout="wide"
)

# =========================
# DATA
# =========================
data = pd.DataFrame({
    "Service": [
        "Car Painting",
        "Android Installation",
        "Rim Installation",
        "Seat Cover Change",
        "Car Upgrading"
    ],
    "Price (Tsh)": [500000, 250000, 150000, 120000, 800000],
    "Status": ["Completed", "Completed", "Pending", "Completed", "Pending"]
})

# =========================
# SIDEBAR MENU
# =========================
menu = st.sidebar.radio("📍 MENU", ["🏠 Home", "🔧 Services", "📲 Book Service"])

# =========================
# HOME (DASHBOARD UI)
# =========================
if menu == "🏠 Home":

    st.markdown(
        "<h1 style='text-align:center; color:#1F618D;'>🚗  Dicksound Workshop App</h1>",
        unsafe_allow_html=True
    )

    st.markdown("### Welcome to your workshop dashboard 👋")
    st.markdown("---")

    # METRIC CARDS (MODERN LOOK)
    col1, col2, col3 = st.columns(3)

    col1.markdown(
        "<div style='background:#E8F8F5;padding:20px;border-radius:15px;text-align:center;'>"
        "<h3>Total</h3><h2>5</h2></div>",
        unsafe_allow_html=True
    )

    col2.markdown(
        "<div style='background:#FEF9E7;padding:20px;border-radius:15px;text-align:center;'>"
        "<h3>Completed</h3><h2>3</h2></div>",
        unsafe_allow_html=True
    )

    col3.markdown(
        "<div style='background:#FDEDEC;padding:20px;border-radius:15px;text-align:center;'>"
        "<h3>Pending</h3><h2>2</h2></div>",
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.subheader("📊 Price Overview")
    st.bar_chart(data.set_index("Service")["Price (Tsh)"])

# =========================
# SERVICES PAGE
# =========================
elif menu == "🔧 Services":

    st.markdown("<h2 style='color:#1F618D;'>🔧 Services</h2>", unsafe_allow_html=True)
    st.markdown("---")

    st.dataframe(data, use_container_width=True)

# =========================
# BOOKING PAGE (WHATSAPP)
# =========================
elif menu == "📲 Book Service":

    st.markdown("<h2 style='color:#25D366;'>📲 Book Service</h2>", unsafe_allow_html=True)
    st.markdown("---")

    phone_number = "0718632621"  

    service = st.selectbox("Choose Service", data["Service"])

    message = f"Hello 👋, I want to book {service} from your workshop."

    whatsapp_url = f"https://wa.me/{phone_number}?text={message}"

    st.markdown(
        f"""
        <a href="{whatsapp_url}" target="_blank">
            <div style="
            background:#25D366;
            padding:15px;
            border-radius:15px;
            text-align:center;
            color:white;
            font-size:18px;
            font-weight:bold;">
            📲 BOOK NOW ON WHATSAPP
            </div>
        </a>
        """,
        unsafe_allow_html=True
    )
