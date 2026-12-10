import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

def get_config(key, default=None):
    try:
        value = st.secrets.get(key)
        if value:
            return value
    except Exception:
        pass

    return os.getenv(key, default)


GEMINI_API_KEY = get_config("GEMINI_API_KEY")
GEMINI_MODEL = get_config("GEMINI_MODEL", "gemini-3.5-flash-lite")

SARVAM_API_KEY = get_config("SARVAM_API_KEY")

SUPABASE_URL = get_config("SUPABASE_URL")
SUPABASE_KEY = get_config("SUPABASE_KEY")