# import os
# import streamlit as st
# from dotenv import load_dotenv

# load_dotenv()

# def get_config(key, default=None):
#     try:
#         value = st.secrets.get(key)
#         if value:
#             return value
#     except Exception:
#         pass

#     return os.getenv(key, default)


# GEMINI_API_KEY = get_config("GEMINI_API_KEY")
# GEMINI_MODEL = get_config("GEMINI_MODEL", "gemini-3.5-flash-lite")

# SARVAM_API_KEY = get_config("SARVAM_API_KEY")

# SUPABASE_URL = get_config("SUPABASE_URL")
# SUPABASE_KEY = get_config("SUPABASE_KEY")

import os
import streamlit as st
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv(override=False)


def get_config(key, default=None):
    """
    Load configuration from Streamlit secrets first,
    then fall back to environment variables.
    """
    try:
        value = st.secrets.get(key)
        if value is not None and str(value).strip():
            return str(value).strip()
    except Exception:
        pass

    value = os.getenv(key)

    if value is not None and value.strip():
        return value.strip()

    return default


# ---------------------------------
# GEMINI CONFIGURATION
# ---------------------------------
GEMINI_API_KEY = get_config("GEMINI_API_KEY")
GEMINI_MODEL = get_config(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)


# ---------------------------------
# SARVAM CONFIGURATION
# ---------------------------------
SARVAM_API_KEY = get_config("SARVAM_API_KEY")


# ---------------------------------
# SUPABASE CONFIGURATION
# ---------------------------------
SUPABASE_URL = get_config("SUPABASE_URL")
SUPABASE_KEY = get_config("SUPABASE_KEY")


# ---------------------------------
# CONFIGURATION VALIDATION
# ---------------------------------
def validate_config():
    missing = []

    if not GEMINI_API_KEY:
        missing.append("GEMINI_API_KEY")

    if not SARVAM_API_KEY:
        missing.append("SARVAM_API_KEY")

    if not SUPABASE_URL:
        missing.append("SUPABASE_URL")

    if not SUPABASE_KEY:
        missing.append("SUPABASE_KEY")

    if missing:
        raise ValueError(
            "Missing configuration: " + ", ".join(missing)
        )

    if not SUPABASE_URL.startswith("https://"):
        raise ValueError("Invalid SUPABASE_URL.")

    return True
