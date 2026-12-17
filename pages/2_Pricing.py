import os
import streamlit as st

def get_secret(key: str, default: str = "#"):
    
    if os.getenv(key):
        return os.getenv(key, default)
    try:
        return st.secrets.get(key, default)
    
    except Exception as e:
        return default

if "stripe_links" not in st.session_state:
    st.session_state["stripe_links"] = {
            
        "free": "",
        "starter": get_secret("STARTER_URL"),
        "pro": get_secret("PRO_URL"),
        "business": get_secret("BUSINESS_URL")
    }

st.set_page_config(
    page_title="Pricing | AI Invoice Extractor",
    page_icon="💰",
    layout="wide"
)

STARTER_URL = st.session_state["stripe_links"]["starter"]
PRO_URL = st.session_state["stripe_links"]["pro"]
BUSINESS_URL = st.session_state["stripe_links"]["business"]

st.title("💰 Pricing")

st.markdown("""
### Simple pricing. No hidden fees.

✅ All plans include exactly the same functionality.

✅ The only difference is the number of invoices you can process each month.
""")

st.divider()

col1, col2, col3, col4 = st.columns(4)

# FREE
with col1:
    with st.container(border=True):

        st.subheader("Free")

        st.header("€0")
        st.caption("per month")

        st.markdown("### 5")
        st.caption("Invoices per month")

        st.write("")
        st.write("")
        st.write("")
        st.write("")

        st.button(
            "Current Plan",
            disabled=True,
            use_container_width=True
        )

# STARTER
with col2:
    with st.container(border=True):

        st.subheader("Starter")

        st.header("€14.99")
        st.caption("per month")

        st.markdown("### 100")
        st.caption("Invoices per month")

        st.write("")
        st.write("")
        st.write("")
        st.write("")

        st.link_button(
            "Start Starter",
            STARTER_URL,
            use_container_width=True
        )

# PRO
with col3:
    with st.container(border=True):

        st.subheader("⭐ Pro")

        st.header("€29.99")
        st.caption("per month")

        st.markdown("### 300")
        st.caption("Invoices per month")
    
        st.write("")
        st.write("")
        st.write("")
        st.write("")

        st.link_button(
            "Start Pro",
            PRO_URL,
            use_container_width=True
        )

# BUSINESS
with col4:
    with st.container(border=True):

        st.subheader("Business")

        st.header("€59.99")
        st.caption("per month")

        st.markdown("### 1000")
        st.caption("Invoices per month")

        st.write("")
        st.write("")
        st.write("")
        st.write("")

        st.link_button(
            "Start Business",
            BUSINESS_URL,
            use_container_width=True
        )

st.divider()

st.header("Everything Included")

f1, f2, f3 = st.columns(3)

with f1:
    st.write("✅ OCR Extraction")
    st.write("✅ AI Invoice Analysis")
    st.write("✅ Smart Validation")

with f2:
    st.write("✅ OCR Confidence Scoring")
    st.write("✅ Dashboard Analytics")
    st.write("✅ Multi-Currency Support")

with f3:
    st.write("✅ Excel Export")
    st.write("✅ CSV Export")
    st.write("✅ JSON Export")
    st.write("✅ XML Export")
    st.write("✅ PDF Export")

st.divider()

st.success(
    "Every plan includes exactly the same features. "
    "Only the monthly invoice limit changes."
)