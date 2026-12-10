import streamlit as st

st.set_page_config(
    page_title="Features | AI Invoice Extractor",
    page_icon="📄",
    layout="wide"
)

st.title("⚡ Features")

st.markdown(
    """
    Discover how AI Invoice Extractor automates invoice processing
    using OCR, AI and smart validation.
    """
)

st.divider()

# Feature Grid

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📄 OCR Extraction")
    st.write(
        """
        Extract invoice data from PDFs,
        scans and images automatically.
        """
    )

with col2:
    st.subheader("🤖 AI Analysis")
    st.write(
        """
        Identify suppliers, invoice numbers,
        dates, VAT amounts and totals.
        """
    )

with col3:
    st.subheader("✅ Smart Validation")
    st.write(
        """
        Automatically validate totals,
        subtotals and VAT calculations.
        """
    )

col4, col5, col6 = st.columns(3)

with col4:
    st.subheader("🌍 Multi-Currency")
    st.write(
        """
        Process invoices in EUR, USD,
        GBP and many other currencies.
        """
    )

with col5:
    st.subheader("📊 Dashboard")
    st.write(
        """
        Monitor invoices, spending,
        VAT amounts and processing results.
        """
    )

with col6:
    st.subheader("📥 Export")
    st.write(
        """
        Export extracted invoice data
        to Excel and CSV.
        """
    )

st.divider()

st.header("How It Works")

step1, step2, step3 = st.columns(3)

with step1:
    st.markdown("""
    ### 1️⃣ Upload

    Upload an invoice
    as a PDF or image.
    """)

with step2:
    st.markdown("""
    ### 2️⃣ Process

    OCR and AI extract
    invoice information automatically.
    """)

with step3:
    st.markdown("""
    ### 3️⃣ Export

    Download the results
    as Excel or CSV.
    """)

st.divider()

st.header("Benefits")

st.success("Reduce manual data entry")

st.success("Improve data accuracy")

st.success("Process invoices in seconds")

st.success("Support multiple currencies")

st.success("Export ready-to-use data")

st.divider()

st.header("Ready to automate invoice processing?")

st.write(
    "Let AI handle repetitive invoice processing tasks so you can focus on your business."
)

st.link_button("🚀 Get Started", "https://facturen.fromadatasolutions.nl/", use_container_width=True)