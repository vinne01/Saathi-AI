
# import streamlit as st
# from datetime import datetime
# from zoneinfo import ZoneInfo

# from config import SUPABASE_URL, SUPABASE_KEY

# from engines.emotion_engine import (
#     detect_emotion,
#     emotion_instruction
# )

# from engines.gemini_engine import generate_reply

# from voice.sarvam_voice import (
#     speech_to_text,
#     text_to_speech
# )

# from database.supabase_client import (
#     get_supabase,
#     save_message,
#     get_chat_history,
#     save_routine,
#     get_routines
# )


# # --------------------------------
# # PAGE CONFIG
# # --------------------------------

# st.set_page_config(
#     page_title="Saathi AI",
#     page_icon="💜",
#     layout="wide"
# )

# st.title("💜 Saathi AI")
# st.caption("Your Voice. Your Feelings. Your Saathi.")


# # --------------------------------
# # SESSION STATE
# # --------------------------------

# defaults = {
#     "access_token": None,
#     "refresh_token": None,
#     "user_id": None,
#     "messages": [],
#     "assistant_name": "Jyoti",
#     "language": "Hinglish",
#     "history_loaded": False
# }

# for key, value in defaults.items():
#     if key not in st.session_state:
#         st.session_state[key] = value


# # --------------------------------
# # SUPABASE CONFIGURATION
# # --------------------------------

# if not SUPABASE_URL or not SUPABASE_KEY:
#     st.error("Please configure your Supabase API keys.")
#     st.stop()


# # --------------------------------
# # LOGIN AND SIGNUP
# # --------------------------------

# if not st.session_state.user_id:

#     st.subheader("Welcome to Saathi AI")

#     login_tab, signup_tab = st.tabs(
#         ["Login", "Create Account"]
#     )

#     with login_tab:

#         email = st.text_input(
#             "Email",
#             key="login_email"
#         )

#         password = st.text_input(
#             "Password",
#             type="password",
#             key="login_password"
#         )

#         if st.button("Login", use_container_width=True):

#             try:
#                 db = get_supabase()

#                 result = db.auth.sign_in_with_password({
#                     "email": email,
#                     "password": password
#                 })

#                 if result.session:

#                     st.session_state.access_token = (
#                         result.session.access_token
#                     )

#                     st.session_state.refresh_token = (
#                         result.session.refresh_token
#                     )

#                     st.session_state.user_id = result.user.id

#                     st.rerun()

#                 else:
#                     st.error("Login session was not created.")

#             except Exception as e:
#                 st.error(f"Login failed: {e}")

#     with signup_tab:

#         new_email = st.text_input(
#             "Create email",
#             key="signup_email"
#         )

#         new_password = st.text_input(
#             "Create password",
#             type="password",
#             key="signup_password"
#         )

#         if st.button("Create Account", use_container_width=True):

#             if not new_email.strip():
#                 st.warning("Please enter your email.")

#             elif len(new_password) < 8:
#                 st.warning(
#                     "Use a password with at least 8 characters."
#                 )

#             else:
#                 try:
#                     db = get_supabase()

#                     result = db.auth.sign_up({
#                         "email": new_email,
#                         "password": new_password
#                     })

#                     if result.session:

#                         st.session_state.access_token = (
#                             result.session.access_token
#                         )

#                         st.session_state.refresh_token = (
#                             result.session.refresh_token
#                         )

#                         st.session_state.user_id = result.user.id

#                         st.rerun()

#                     else:
#                         st.success(
#                             "Account created! Check your email "
#                             "for verification, then log in."
#                         )

#                 except Exception as e:
#                     st.error(f"Signup failed: {e}")

#     st.stop()


# # --------------------------------
# # RESTORE USER SESSION
# # --------------------------------

# try:

#     db = get_supabase(
#         st.session_state.access_token,
#         st.session_state.refresh_token
#     )

# except Exception as e:

#     st.error(f"Session expired or invalid: {e}")

#     if st.button("Return to login"):

#         for key in [
#             "user_id",
#             "access_token",
#             "refresh_token",
#             "messages",
#             "history_loaded"
#         ]:
#             st.session_state.pop(key, None)

#         st.rerun()

#     st.stop()


# user_id = st.session_state.user_id


# # --------------------------------
# # LOAD CHAT HISTORY
# # --------------------------------

# if not st.session_state.history_loaded:

#     try:

#         rows = get_chat_history(db, user_id)

#         st.session_state.messages = [
#             {
#                 "role": row["role"],
#                 "content": row["message"]
#             }
#             for row in rows
#         ]

#         st.session_state.history_loaded = True

#     except Exception as e:
#         st.error(f"Could not load chat history: {e}")


# # --------------------------------
# # SIDEBAR SETTINGS
# # --------------------------------

# with st.sidebar:

#     st.title("⚙️ Settings")

#     assistant_name = st.text_input(
#         "Assistant name",
#         value=st.session_state.assistant_name
#     )

#     language_options = [
#         "Hindi",
#         "English",
#         "Hinglish"
#     ]

#     language = st.selectbox(
#         "Conversation language",
#         language_options,
#         index=language_options.index(
#             st.session_state.language
#         )
#     )

#     voice_enabled = st.checkbox(
#         "Enable female-sounding voice reply",
#         value=True
#     )

#     # Save settings in session state
#     st.session_state.assistant_name = (
#         assistant_name.strip() or "Jyoti"
#     )

#     st.session_state.language = language

#     # Save profile in Supabase
#     try:

#         db.table("user_profiles").upsert({
#             "id": user_id,
#             "assistant_name": st.session_state.assistant_name,
#             "language": language
#         }).execute()

#     except Exception as e:
#         st.warning(f"Profile not saved: {e}")

#     st.divider()

#     # --------------------------------
#     # DAILY ROUTINE
#     # --------------------------------

#     st.subheader("📅 Daily Routine")

#     activity = st.text_input(
#         "Activity",
#         placeholder="Library / Walking / Study"
#     )

#     activity_time = st.time_input(
#         "Activity time",
#         value=datetime.strptime(
#             "09:00", "%H:%M"
#         ).time()
#     )

#     if st.button("Save Routine"):

#         if activity.strip():

#             try:

#                 save_routine(
#                     db,
#                     user_id,
#                     activity,
#                     activity_time
#                 )

#                 st.success("Routine saved!")

#             except Exception as e:
#                 st.error(f"Routine error: {e}")

#         else:
#             st.warning("Enter an activity name.")

#     st.subheader("Your Saved Routines")

#     try:

#         routines = get_routines(db, user_id)

#         for routine in routines:

#             st.write(
#                 f"🕒 {routine['activity_time']} - "
#                 f"{routine['activity']}"
#             )

#     except Exception as e:
#         st.warning(f"Could not load routines: {e}")

#     st.divider()

#     if st.button("Clear Chat Screen"):

#         st.session_state.messages = []
#         st.rerun()

#     if st.button("Logout"):

#         try:
#             db.auth.sign_out()
#         except Exception:
#             pass

#         for key in list(st.session_state.keys()):
#             del st.session_state[key]

#         st.rerun()


# # --------------------------------
# # CURRENT TIME AND ROUTINE CONTEXT
# # --------------------------------

# now = datetime.now(ZoneInfo("Asia/Kolkata"))

# time_context = now.strftime(
#     "%A, %d %B %Y, %I:%M %p"
# )

# routine_context = ""

# try:

#     routines = get_routines(db, user_id)

#     routine_context = "\n".join(
#         [
#             f"{r['activity']} at {r['activity_time']}"
#             for r in routines
#         ]
#     )

# except Exception:
#     pass


# # --------------------------------
# # DISPLAY OLD MESSAGES
# # --------------------------------

# for message in st.session_state.messages:

#     with st.chat_message(message["role"]):
#         st.markdown(message["content"])


# # --------------------------------
# # PROCESS USER MESSAGE
# # --------------------------------

# def process_message(message):

#     if not message or not message.strip():
#         return

#     # Save user message in session
#     st.session_state.messages.append({
#         "role": "user",
#         "content": message
#     })

#     # Save user message in Supabase
#     try:

#         save_message(
#             db,
#             user_id,
#             "user",
#             message
#         )

#     except Exception as e:
#         st.warning(f"Chat could not be saved: {e}")

#     # Detect emotion
#     emotion = detect_emotion(message)

#     # --------------------------------
#     # CRISIS RESPONSE
#     # --------------------------------

#     if emotion == "crisis":

#         if st.session_state.language == "English":

#             answer = (
#                 "I'm sorry things feel so difficult right now. "
#                 "Your safety matters. Please tell a trusted adult "
#                 "or someone you trust right now, and try not to "
#                 "stay alone. If you may be in immediate danger, "
#                 "contact emergency services. In India, call 112."
#             )

#         else:

#             answer = (
#                 "मुझे दुख है कि आप इस समय इतनी मुश्किल महसूस कर रहे हैं। "
#                 "आपकी सुरक्षा सबसे ज़रूरी है। कृपया अभी किसी "
#                 "भरोसेमंद बड़े व्यक्ति या अपने विश्वसनीय इंसान को "
#                 "बताएँ और अकेले न रहें। अगर तुरंत खतरा है, "
#                 "तो आपातकालीन सेवा से संपर्क करें। "
#                 "भारत में 112 पर कॉल कर सकते हैं।"
#             )

#     else:

#         # --------------------------------
#         # GEMINI AI RESPONSE
#         # --------------------------------

#         guidance = emotion_instruction(emotion)

#         try:

#             answer = generate_reply(
#                 message=message,
#                 emotion=emotion,
#                 emotion_context=guidance,

#                 history=st.session_state.messages[:-1],

#                 routine_context=(
#                     f"Current local time: {time_context}\n"
#                     f"Preferred language: "
#                     f"{st.session_state.language}\n"
#                     f"Saved routines:\n{routine_context}"
#                 ),

#                 # IMPORTANT: Pass selected assistant name
#                 assistant_name=st.session_state.assistant_name
#             )

#         except Exception as e:

#             st.error(f"Gemini error: {e}")

#             answer = (
#                 "Sorry, I couldn't generate a reply right now. "
#                 "Please try again."
#             )

#     # --------------------------------
#     # SAVE ASSISTANT RESPONSE
#     # --------------------------------

#     st.session_state.messages.append({
#         "role": "assistant",
#         "content": answer
#     })

#     try:

#         save_message(
#             db,
#             user_id,
#             "assistant",
#             answer
#         )

#     except Exception as e:
#         st.warning(f"Reply could not be saved: {e}")

#     # --------------------------------
#     # DISPLAY RESPONSE
#     # --------------------------------

#     with st.chat_message("assistant"):

#         st.markdown(answer)

#         # --------------------------------
#         # SARVAM FEMALE VOICE
#         # --------------------------------

#         if voice_enabled:

#             try:

#                 audio_bytes = text_to_speech(
#                     answer,
#                     language=st.session_state.language
#                 )

#                 if audio_bytes:
#                     st.audio(
#                         audio_bytes,
#                         format="audio/wav"
#                     )

#             except Exception as e:
#                 st.warning(f"Voice error: {e}")


# # --------------------------------
# # TEXT INPUT
# # --------------------------------

# user_message = st.chat_input(
#     "Talk to Saathi AI..."
# )

# if user_message:
#     process_message(user_message)


# # --------------------------------
# # VOICE INPUT
# # --------------------------------

# st.divider()

# st.subheader("🎙️ Talk using your voice")

# audio_file = st.audio_input(
#     "Record your message",
#     sample_rate=16000
# )

# if audio_file:

#     if st.button("Convert Voice and Send"):

#         try:

#             transcript = speech_to_text(audio_file)

#             if transcript and transcript.strip():

#                 st.success(f"You said: {transcript}")

#                 process_message(transcript)

#             else:
#                 st.warning("No speech detected. Please try again.")

#         except Exception as e:
#             st.error(f"Voice recognition error: {e}")

import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo

from config import SUPABASE_URL, SUPABASE_KEY

from engines.emotion_engine import (
    detect_emotion,
    emotion_instruction
)

from engines.gemini_engine import generate_reply

from voice.sarvam_voice import (
    speech_to_text,
    text_to_speech
)

from database.supabase_client import (
    get_supabase,
    save_message,
    get_chat_history,
    save_routine,
    get_routines
)


# --------------------------------
# PAGE CONFIG
# --------------------------------

st.set_page_config(
    page_title="Saathi AI",
    page_icon="💜",
    layout="wide"
)

st.title("💜 Saathi AI")
st.caption("Your Voice. Your Feelings. Your Saathi.")


# --------------------------------
# SESSION STATE
# --------------------------------

defaults = {
    "access_token": None,
    "refresh_token": None,
    "user_id": None,
    "messages": [],
    "assistant_name": "Jyoti",
    "language": "Hinglish",
    "history_loaded": False,
    "voice_input_version": 0,
    "audio_cache": {}
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------------
# SUPABASE CONFIGURATION
# --------------------------------

if not SUPABASE_URL or not SUPABASE_KEY:
    st.error("Please configure your Supabase API keys.")
    st.stop()


# --------------------------------
# LOGIN AND SIGNUP
# --------------------------------

if not st.session_state.user_id:

    st.subheader("Welcome to Saathi AI")

    login_tab, signup_tab = st.tabs(
        ["Login", "Create Account"]
    )

    with login_tab:

        email = st.text_input(
            "Email",
            key="login_email"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login", use_container_width=True):

            try:
                db = get_supabase()

                result = db.auth.sign_in_with_password({
                    "email": email,
                    "password": password
                })

                if result.session:

                    st.session_state.access_token = (
                        result.session.access_token
                    )

                    st.session_state.refresh_token = (
                        result.session.refresh_token
                    )

                    st.session_state.user_id = result.user.id

                    st.rerun()

                else:
                    st.error("Login session was not created.")

            except Exception as e:
                st.error(f"Login failed: {e}")

    with signup_tab:

        new_email = st.text_input(
            "Create email",
            key="signup_email"
        )

        new_password = st.text_input(
            "Create password",
            type="password",
            key="signup_password"
        )

        if st.button("Create Account", use_container_width=True):

            if not new_email.strip():
                st.warning("Please enter your email.")

            elif len(new_password) < 8:
                st.warning(
                    "Use a password with at least 8 characters."
                )

            else:
                try:
                    db = get_supabase()

                    result = db.auth.sign_up({
                        "email": new_email,
                        "password": new_password
                    })

                    if result.session:

                        st.session_state.access_token = (
                            result.session.access_token
                        )

                        st.session_state.refresh_token = (
                            result.session.refresh_token
                        )

                        st.session_state.user_id = result.user.id

                        st.rerun()

                    else:
                        st.success(
                            "Account created! Check your email "
                            "for verification, then log in."
                        )

                except Exception as e:
                    st.error(f"Signup failed: {e}")

    st.stop()


# --------------------------------
# RESTORE USER SESSION
# --------------------------------

try:

    db = get_supabase(
        st.session_state.access_token,
        st.session_state.refresh_token
    )

except Exception as e:

    st.error(f"Session expired or invalid: {e}")

    if st.button("Return to login"):

        for key in [
            "user_id",
            "access_token",
            "refresh_token",
            "messages",
            "history_loaded"
        ]:
            st.session_state.pop(key, None)

        st.rerun()

    st.stop()


user_id = st.session_state.user_id


# --------------------------------
# LOAD CHAT HISTORY
# --------------------------------

if not st.session_state.history_loaded:

    try:

        rows = get_chat_history(db, user_id)

        st.session_state.messages = [
            {
                "role": row["role"],
                "content": row["message"]
            }
            for row in rows
        ]

        st.session_state.history_loaded = True

    except Exception as e:
        st.error(f"Could not load chat history: {e}")


# --------------------------------
# SIDEBAR SETTINGS
# --------------------------------

with st.sidebar:

    st.title("⚙️ Settings")

    assistant_name = st.text_input(
        "Assistant name",
        value=st.session_state.assistant_name
    )

    language_options = [
        "Hindi",
        "English",
        "Hinglish"
    ]

    language = st.selectbox(
        "Conversation language",
        language_options,
        index=language_options.index(
            st.session_state.language
        )
    )

    voice_enabled = st.checkbox(
        "Enable female-sounding voice reply",
        value=True
    )

    # Save settings in session state
    st.session_state.assistant_name = (
        assistant_name.strip() or "Jyoti"
    )

    st.session_state.language = language

    # Save profile in Supabase
    try:

        db.table("user_profiles").upsert({
            "id": user_id,
            "assistant_name": st.session_state.assistant_name,
            "language": language
        }).execute()

    except Exception as e:
        st.warning(f"Profile not saved: {e}")

    st.divider()

    # --------------------------------
    # DAILY ROUTINE
    # --------------------------------

    st.subheader("📅 Daily Routine")

    activity = st.text_input(
        "Activity",
        placeholder="Library / Walking / Study"
    )

    activity_time = st.time_input(
        "Activity time",
        value=datetime.strptime(
            "09:00", "%H:%M"
        ).time()
    )

    if st.button("Save Routine"):

        if activity.strip():

            try:

                save_routine(
                    db,
                    user_id,
                    activity,
                    activity_time
                )

                st.success("Routine saved!")

            except Exception as e:
                st.error(f"Routine error: {e}")

        else:
            st.warning("Enter an activity name.")

    st.subheader("Your Saved Routines")

    try:

        routines = get_routines(db, user_id)

        for routine in routines:

            st.write(
                f"🕒 {routine['activity_time']} - "
                f"{routine['activity']}"
            )

    except Exception as e:
        st.warning(f"Could not load routines: {e}")

    st.divider()

    if st.button("Clear Chat Screen"):

        st.session_state.messages = []
        st.rerun()

    if st.button("Logout"):

        try:
            db.auth.sign_out()
        except Exception:
            pass

        for key in list(st.session_state.keys()):
            del st.session_state[key]

        st.rerun()


# --------------------------------
# CURRENT TIME AND ROUTINE CONTEXT
# --------------------------------

now = datetime.now(ZoneInfo("Asia/Kolkata"))

time_context = now.strftime(
    "%A, %d %B %Y, %I:%M %p"
)

routine_context = ""

try:

    routines = get_routines(db, user_id)

    routine_context = "\n".join(
        [
            f"{r['activity']} at {r['activity_time']}"
            for r in routines
        ]
    )

except Exception:
    pass


# --------------------------------
# DISPLAY OLD MESSAGES
# --------------------------------

# --------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------

for index, message in enumerate(st.session_state.messages):

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if (
            message["role"] == "assistant"
            and index in st.session_state.audio_cache
        ):
            st.audio(
                st.session_state.audio_cache[index],
                format="audio/wav"
            )

# --------------------------------
# PROCESS USER MESSAGE
# --------------------------------

def process_message(message):

    if not message or not message.strip():
        return

    # Save user message in session
    st.session_state.messages.append({
        "role": "user",
        "content": message
    })

    # Save user message in Supabase
    try:

        save_message(
            db,
            user_id,
            "user",
            message
        )

    except Exception as e:
        st.warning(f"Chat could not be saved: {e}")

    # Detect emotion
    emotion = detect_emotion(message)

    # --------------------------------
    # CRISIS RESPONSE
    # --------------------------------

    if emotion == "crisis":

        if st.session_state.language == "English":

            answer = (
                "I'm sorry things feel so difficult right now. "
                "Your safety matters. Please tell a trusted adult "
                "or someone you trust right now, and try not to "
                "stay alone. If you may be in immediate danger, "
                "contact emergency services. In India, call 112."
            )

        else:

            answer = (
                "मुझे दुख है कि आप इस समय इतनी मुश्किल महसूस कर रहे हैं। "
                "आपकी सुरक्षा सबसे ज़रूरी है। कृपया अभी किसी "
                "भरोसेमंद बड़े व्यक्ति या अपने विश्वसनीय इंसान को "
                "बताएँ और अकेले न रहें। अगर तुरंत खतरा है, "
                "तो आपातकालीन सेवा से संपर्क करें। "
                "भारत में 112 पर कॉल कर सकते हैं।"
            )

    else:

        # --------------------------------
        # GEMINI AI RESPONSE
        # --------------------------------

        guidance = emotion_instruction(emotion)

        try:

            answer = generate_reply(
                message=message,
                emotion=emotion,
                emotion_context=guidance,

                history=st.session_state.messages[:-1],

                routine_context=(
                    f"Current local time: {time_context}\n"
                    f"Preferred language: "
                    f"{st.session_state.language}\n"
                    f"Saved routines:\n{routine_context}"
                ),

                # IMPORTANT: Pass selected assistant name
                assistant_name=st.session_state.assistant_name
            )

        except Exception as e:

            st.error(f"Gemini error: {e}")

            answer = (
                "Sorry, I couldn't generate a reply right now. "
                "Please try again."
            )

    # --------------------------------
    # SAVE ASSISTANT RESPONSE
    # --------------------------------

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    try:

        save_message(
            db,
            user_id,
            "assistant",
            answer
        )

    except Exception as e:
        st.warning(f"Reply could not be saved: {e}")

    # --------------------------------
    # DISPLAY RESPONSE
    # --------------------------------
    # --------------------------------
    # GENERATE AND CACHE VOICE
    # --------------------------------

    if voice_enabled:

        try:
            audio_bytes = text_to_speech(
                answer,
                language=st.session_state.language
            )

            if audio_bytes:
                assistant_index = len(
                    st.session_state.messages
                ) - 1

                st.session_state.audio_cache[
                    assistant_index
                ] = audio_bytes

        except Exception as e:
            st.warning(f"Voice error: {e}")
    

        # --------------------------------
        # SARVAM FEMALE VOICE
        # --------------------------------

        if voice_enabled:

            try:

                audio_bytes = text_to_speech(
                    answer,
                    language=st.session_state.language
                )

                if audio_bytes:
                    st.audio(
                        audio_bytes,
                        format="audio/wav"
                    )

            except Exception as e:
                st.warning(f"Voice error: {e}")


# --------------------------------
# TEXT INPUT
# --------------------------------

user_message = st.chat_input(
    "Talk to Saathi AI..."
)

if user_message:
    process_message(user_message)


# --------------------------------
# VOICE INPUT
# --------------------------------

# --------------------------------
# VOICE INPUT
# --------------------------------

st.divider()
st.subheader("🎙️ Talk using your voice")

audio_file = st.audio_input(
    "Record your message",
    sample_rate=16000,
    key=f"voice_input_{st.session_state.voice_input_version}"
)

if audio_file:

    if st.button(
        "Convert Voice and Send",
        key=f"send_voice_{st.session_state.voice_input_version}"
    ):

        try:

            with st.spinner("Understanding your voice..."):

                transcript = speech_to_text(audio_file)

            if transcript and transcript.strip():

                # Reset microphone for next recording
                st.session_state.voice_input_version += 1

                process_message(transcript)

                # Render updated messages and fresh microphone
                st.rerun()

            else:
                st.warning("No speech detected. Please try again.")

        except Exception as e:
            st.error(f"Voice recognition error: {e}")
