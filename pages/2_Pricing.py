import streamlit as st

st.set_page_config(
    page_title="Pricing | AI Invoice Extractor",
    page_icon="📄",
    layout="wide"
)

st.title("💰 Pricing")

st.write("""
Simple, transparent pricing with all features included.

Choose the plan that matches your monthly invoice volume.
""")

st.divider()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.subheader("Free")
    st.header("€0")

    st.write("✅ 10 invoices / month")
    st.write("✅ All features included")
    st.write("✅ OCR Extraction")
    st.write("✅ AI Analysis")
    st.write("✅ Smart Validation")
    st.write("✅ Dashboard Analytics")

with col2:
    st.subheader("Starter")
    st.header("€2.49 / month")

    st.write("✅ 50 invoices / month")
    st.write("✅ All features included")
    st.write("✅ Best for freelancers")

with col3:
    st.subheader("Pro ⭐")
    st.header("€4.99 / month")

    st.write("✅ 200 invoices / month")
    st.write("✅ All features included")
    st.write("✅ Best for small businesses")

with col4:
    st.subheader("Business")
    st.header("€9.99 / month")

    st.write("✅ 1000 invoices / month")
    st.write("✅ All features included")
    st.write("✅ Best for accountants")

st.divider()

st.header("All Plans Include")

feature1, feature2, feature3 = st.columns(3)

with feature1:
    st.write("✅ OCR Extraction")
    st.write("✅ AI Analysis")
    st.write("✅ Smart Validation")

with feature2:
    st.write("✅ OCR Confidence Scoring")
    st.write("✅ Dashboard Analytics")
    st.write("✅ Multi-Currency Support")

with feature3:
    st.write("✅ Excel Export")
    st.write("✅ CSV Export")
    st.write("✅ JSON Export")

st.divider()

st.header("Why So Affordable?")

st.write("""
AI Invoice Extractor is designed to make invoice automation
accessible for freelancers, small businesses and accountants.

All plans include the same functionality. The only difference
is the number of invoices you can process each month.
""")

st.divider()

st.header("Need More Capacity?")

st.write("""
Need more than 1000 invoices per month or looking for a
custom automation solution?

Contact us for a custom plan.
""")

st.link_button(
    "📬 Contact Us",
    "mailto:maartenfroma@hotmail.com",
    use_container_width=True
)