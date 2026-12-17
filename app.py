import streamlit as st
import os
import logging

from dotenv import load_dotenv

load_dotenv()


logging.basicConfig(level=logging.INFO)

def get_secrets(key: str, default: str = "#") -> str:
    value = os.getenv(key)
    if value:
        return value
    try:
        return st.secrets.get(key, default)
    
    except Exception as e:
        logging.error(f"Error retrieving secret for key '{key}': {e}")
        print(f"Error retrieving secret for key '{key}': {e}")
        
        return default
    

# Stripe links
FREE_URL = "#"
STARTER_URL = get_secrets("STARTER_URL", "#")
PRO_URL = get_secrets("PRO_URL", "#")
BUSINESS_URL = get_secrets("BUSINESS_URL", "#")   


# Set page configuration for the Streamlit app
st.set_page_config(
    page_title="AI Invoice Extractor",
    page_icon="📄",
    layout="wide"
)

# Define pages for the Streamlit app
home_page =st.Page("pages/0_Home.py", title="Home")   
features_page = st.Page("pages/1_Features.py", title="Features")
pricing_page = st.Page("pages/2_Pricing.py", title="Pricing")
faq_page = st.Page("pages/3_FAQ.py", title="FAQ")
contact_page = st.Page("pages/4_Contact.py", title="Contact")    

# Create navigation for the Streamlit app
pages=st.navigation([home_page, features_page, pricing_page, faq_page, contact_page])

pages.run()