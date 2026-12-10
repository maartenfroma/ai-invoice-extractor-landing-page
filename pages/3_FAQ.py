import streamlit as st

st.set_page_config(
    page_title="FAQ | AI Invoice Extractor",
    page_icon="📄",
    layout="wide"
)

st.title("❓ Frequently Asked Questions")

st.write("""
Find answers to common questions about AI Invoice Extractor,
invoice automation and OCR-powered data extraction.
""")

st.divider()

with st.expander("📄 What file formats are supported?"):
    st.write("""
AI Invoice Extractor supports:

✅ PDF invoices

✅ JPG images

✅ PNG images

✅ Scanned invoice documents

Both digital and scanned invoices can be processed.
""")

with st.expander("🤖 How accurate is the extraction?"):
    st.write("""
AI Invoice Extractor combines OCR technology, Artificial Intelligence,
validation checks and confidence scoring to maximize extraction accuracy.

Results may vary depending on document quality, image resolution,
language and invoice layout.
""")

with st.expander("✅ What is OCR confidence scoring?"):
    st.write("""
Confidence scoring helps identify values that may require manual review.

Higher confidence scores indicate a higher likelihood that extracted
invoice information is correct.

This allows users to focus attention on uncertain fields rather than
reviewing every invoice manually.
""")

with st.expander("🌍 Which currencies are supported?"):
    st.write("""
AI Invoice Extractor supports multiple currencies.

Invoice values can be converted to EUR for reporting and dashboard
analytics while preserving the original currency information.
""")

with st.expander("📊 What information can be extracted?"):
    st.write("""
Commonly extracted fields include:

✅ Supplier Name

✅ Invoice Number

✅ Invoice Date

✅ Currency

✅ VAT Amount

✅ Total Amount Including VAT

✅ Payment Information
""")

with st.expander("📤 Can I export invoice data?"):
    st.write("""
Export options include:

✅ Excel Export

✅ CSV Export

✅ JSON Export

This makes it easy to use invoice data in accounting,
reporting and business workflows.
""")

with st.expander("📈 What is included in the dashboard?"):
    st.write("""
The dashboard provides insights into:

✅ Invoice volume

✅ Spending trends

✅ VAT amounts

✅ Currency information

✅ Processed invoices

✅ Financial reporting metrics
""")

with st.expander("🔒 Is my invoice data secure?"):
    st.write("""
Invoices are linked to authenticated user accounts.

Each user can only access invoices associated with their own account.

Authentication and account-based access control help protect invoice data.
""")

with st.expander("🚀 Can I upload multiple invoices at once?"):
    st.write("""
Yes.

Multiple invoices can be uploaded and processed in a single batch,
helping users save time and automate repetitive administrative tasks.
""")

with st.expander("💰 Do all pricing plans include the same features?"):
    st.write("""
Yes.

All plans include the same features and functionality.

The only difference between subscription plans is the monthly invoice
processing limit.
""")

with st.expander("⬆️ Can I upgrade later?"):
    st.write("""
Absolutely.

As your business grows, you can move to a higher subscription plan
with increased invoice processing capacity.
""")

with st.expander("🏢 Who is AI Invoice Extractor designed for?"):
    st.write("""
AI Invoice Extractor is suitable for:

✅ Freelancers

✅ Small Businesses

✅ Accountants

✅ Bookkeepers

✅ Administrative Teams

✅ Consultants
""")

st.divider()

st.header("Still Have Questions?")

st.write("""
Need help, have a feature request or looking for a custom automation solution?

We're always happy to hear from you.
""")

st.link_button(
    "📬 Contact Us",
    "mailto:maartenfroma@hotmail.com",
    use_container_width=True
)