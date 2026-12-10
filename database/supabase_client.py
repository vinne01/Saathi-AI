
import base64
from supabase import create_client
from sarvamai import SarvamAI

from config import (
    SUPABASE_URL,
    SUPABASE_KEY,
    SARVAM_API_KEY
)

# =====================================
# 1. SUPABASE CONNECTION
# =====================================

def get_supabase(access_token=None, refresh_token=None):

    if not SUPABASE_URL or not SUPABASE_KEY:
        raise ValueError("Supabase keys are missing.")

    db = create_client(SUPABASE_URL, SUPABASE_KEY)

    if access_token and refresh_token:
        db.auth.set_session(
            access_token,
            refresh_token
        )

    return db


# =====================================
# 2. CHAT HISTORY
# =====================================

def save_message(db, user_id, role, message):

    return db.table("chat_history").insert({
        "user_id": user_id,
        "role": role,
        "message": message
    }).execute()


def get_chat_history(db, user_id):

    result = (
        db.table("chat_history")
        .select("role,message,created_at")
        .eq("user_id", user_id)
        .order("created_at")
        .limit(50)
        .execute()
    )

    return result.data or []


# =====================================
# 3. DAILY ROUTINES
# =====================================

def save_routine(db, user_id, activity, activity_time):

    return db.table("daily_routines").insert({
        "user_id": user_id,
        "activity": activity,
        "activity_time": str(activity_time)
    }).execute()


def get_routines(db, user_id):

    result = (
        db.table("daily_routines")
        .select("activity,activity_time")
        .eq("user_id", user_id)
        .execute()
    )

    return result.data or []


# =====================================
# 4. SARVAM AI CONNECTION
# =====================================

sarvam = None

if SARVAM_API_KEY:
    sarvam = SarvamAI(
        api_subscription_key=SARVAM_API_KEY
    )


# =====================================
# 5. SPEECH TO TEXT
# =====================================

def speech_to_text(audio_file):

    if sarvam is None:
        raise ValueError("Sarvam API key is missing.")

    audio_file.seek(0)

    result = sarvam.speech_to_text.transcribe(
        file=audio_file,
        model="saaras:v4",
        mode="transcribe"
    )

    return result.transcript


# =====================================
# 6. TEXT TO SPEECH - FEMALE VOICE
# =====================================

def text_to_speech(text, language="Hinglish"):

    if sarvam is None:
        raise ValueError("Sarvam API key is missing.")

    # Language selection using if-else

    if language == "Hindi":

        language_code = "hi-IN"
        speaker = "simran"

    elif language == "English":

        language_code = "en-IN"
        speaker = "simran"

    else:

        language_code = "hi-IN"
        speaker = "simran"

    response = sarvam.text_to_speech.convert(
        text=text[:2500],
        language_code=language_code,
        model="bulbul:v3",
        speaker=speaker
    )

    audio_bytes = base64.b64decode(
        response.audios[0]
    )

    return audio_bytes
