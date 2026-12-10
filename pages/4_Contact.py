import streamlit as st

st.set_page_config(
    page_title="Contact | AI Invoice Extractor",
    page_icon="📄",
    layout="wide"
)

st.title("📬 Contact")

st.markdown("""
Interested in AI Invoice Extractor, automation solutions,
or custom AI-powered business tools?

Let's connect.
""")

st.divider()

# ABOUT

st.header("About AI Invoice Extractor")

st.write("""
AI Invoice Extractor is an AI-powered invoice processing platform designed
to automate invoice extraction, validation and export workflows.

By combining OCR technology and Artificial Intelligence,
AI Invoice Extractor helps businesses reduce manual data entry,
improve accuracy and save valuable time.
""")

st.divider()

# ==================================================
# CONTACT INFORMATION
# ==================================================

st.header("Contact Information")

col1, col2 = st.columns(2)

with col1:
    st.subheader("👤 Founder")

    st.write("Maarten Froma")
    st.write("Froma Data Solutions")
    st.write("Castricum, Netherlands")

    st.write("📧 maartenfroma@hotmail.com")

with col2:
    st.subheader("Professional Profiles")

    st.link_button(
        "💼 LinkedIn",
        "https://www.linkedin.com/in/maarten-froma"
    )

    st.link_button(
        "💻 GitHub",
        "https://github.com/maartenfroma"
    )

st.divider()

# ==================================================
# BUSINESS INQUIRIES
# ==================================================
st.header("Business Inquiries")

st.write("""
Interested in AI Invoice Extractor, OCR automation,
AI-powered document processing or custom business software?

Feel free to get in touch.
""")

st.link_button(
    "📬 Send Email",
    "mailto:maartenfroma@hotmail.com",
    use_container_width=True
)
st.divider()

# SERVICES

st.header("Available For Freelance Projects")

col1, col2, col3 = st.columns(3)

with col1:
    st.write("✅ AI Automation")
    st.write("✅ OCR Solutions")
    st.write("✅ Document Processing")

with col2:
    st.write("✅ Python Development")
    st.write("✅ Data Extraction")
    st.write("✅ Streamlit Applications")

with col3:
    st.write("✅ PostgreSQL")
    st.write("✅ Workflow Automation")
    st.write("✅ Custom Business Tools")

st.divider()

# FEEDBACK

st.header("💡 Feature Requests & Feedback")

st.write("""
AI Invoice Extractor is continuously improving.

Suggestions for new functionality, workflow improvements,
integrations and user experience enhancements are always welcome.
""")

st.info("""
User feedback plays an important role in shaping future releases.
If there is a feature you would like to see, let us know.
""")

st.divider()

# DEMO

st.header("Interested in AI Invoice Extractor?")

st.write("""
Whether you are looking for an invoice processing solution,
a custom automation tool, or a freelance developer for your project,
feel free to get in touch.
""")

st.success(
    "Open to freelance projects, collaborations, feature requests and SaaS partnerships for AI Invoice Extractor."
)