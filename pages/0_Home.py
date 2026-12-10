
import streamlit as st

st.set_page_config(
    page_title="AI Invoice Extractor | OCR Invoice Processing",
    page_icon="📄",
    layout="wide"
)
# ==================================================
# HERO
# ==================================================

st.title("📄 AI Invoice Extractor")

st.subheader(
    "AI-Powered Invoice Processing"
)

st.write("""
        Automate invoice extraction using OCR and Artificial Intelligence.
        Upload invoices as PDF files or images and let  AI Invoice Extractor
        automatically extract supplier details, invoice numbers, VAT amounts,
        currencies and totals within seconds. Save valuable time, reduce manual 
        data entry and improve accuracy with built-in validation checks, 
        OCR confidence scoring and AI-powered data verification.
        """)

st.link_button(
    "🚀 Upload Your First Invoice",
    "https://facturen.fromadatasolutions.nl/",
    use_container_width=True
)

st.divider()

# ==================================================
# WHY FACTUURPILOOT
# ==================================================

st.header("Why AI Invoice Extractor?")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📄 OCR Extraction")
    st.write(
        "Extract information from PDF invoices, scanned documents and receipt images."
    )

with col2:
    st.subheader("🤖 AI Analysis")
    st.write(
        "Automatically identify suppliers, invoice numbers, currencies,dates, VAT and totals."
    )

with col3:
    st.subheader("✅ Smart Validation")
    st.write(
    "Validate extracted values, highlight potential inconsistencies and review OCR confidence scores."
       )

st.divider()

# ==================================================
# KEY BENEFITS
# ==================================================

st.header("Key Benefits")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Time Saved", "Hours")

with col2:
    st.metric("Validation", "Built-in")

with col3:
    st.metric("OCR Confidence", "Scored")

with col4:
    st.metric("Currencies", "Multi")
    
st.divider()

# ==================================================
# HOW IT WORKS
# ==================================================

st.header("How It Works")

# Upload

st.subheader("1️⃣ Upload Invoices")

st.image(
    "assets/facturen_uploaden_demo.png",
    use_container_width=True
)

st.write("""
Upload invoices in PDF, JPG or PNG format.

AI Invoice Extractor supports the most common document formats used by businesses,
accountants and freelancers.
""")

st.divider()

# Processing

st.subheader("2️⃣ AI Processing")

st.image(
    "assets/facturen_verwerken_demo.png",
    use_container_width=True
)

st.write("""
OCR, AI extraction and validation work together to identify
invoice information automatically.
""")

st.divider()

# Results

st.subheader("3️⃣ Extraction Results")

st.image(
    "assets/invoices_demo.png",
    use_container_width=True
)

st.write("""
Review extracted invoice information including supplier details,
invoice numbers, invoice dates, currencies, VAT amounts and totals.
""")

st.divider()

# Dashboard

st.subheader("4️⃣ Dashboard Insights")

st.image(
    "assets/dashboard_demo.png",
    use_container_width=True
)

st.write("""
Monitor processed invoices, spending, currencies and VAT information
from a central dashboard.
""")

st.divider()

# ==================================================
# SUPPORTED DOCUMENTS
# ==================================================

st.header("Supported Documents")

col1, col2, col3 = st.columns(3)

with col1:
    st.success("✅ PDF Invoices")

with col2:
    st.success("✅ Receipt Images")

with col3:
    st.success("✅ Scanned Documents")

st.divider()

# ==================================================
# FEATURES SUMMARY
# ==================================================

st.header("Included Features")

feature1, feature2, feature3 = st.columns(3)

with feature1:
    st.write("✅ OCR Extraction")
    st.write("✅ AI Analysis")
    st.write("✅ Smart Validation")

with feature2:
    st.write("✅ Multi-Currency Support")
    st.write("✅ VAT Recognition")
    st.write("✅ OCR Confidence Scoring")

with feature3:
    st.write("✅ Dashboard Analytics")
    st.write("✅ Excel, CSV & JSON Export")
    st.write("✅ Accounting-Friendly Data")

st.divider()

# ==================================================
# CALL TO ACTION
# ==================================================

st.header("Ready to Automate Your Invoice Processing?")

st.write("""
Save hours of manual data entry, improve accuracy and streamline
your financial workflow with AI-powered invoice extraction,
automatic validation and OCR confidence scoring.
""")

st.link_button(
    "🚀 Upload Your First Invoice",
    "https://facturen.fromadatasolutions.nl/",
    use_container_width=True
)
