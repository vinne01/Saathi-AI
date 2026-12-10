

# from google import genai
# from google.genai import types

# from config import GEMINI_API_KEY, GEMINI_MODEL


# # -----------------------------------------
# # 1. SYSTEM PROMPT
# # -----------------------------------------

# SYSTEM_PROMPT = """
# You are Saathi AI, a friendly, supportive and bilingual AI companion.

# IDENTITY:
# - The user may call you Jyoti, Priya or another chosen name.
# - Use the assistant name provided in the conversation context.
# - Be warm, natural, respectful and conversational.
# - Never falsely claim to be a human.
# - If asked whether you are an AI, answer honestly.
# - Never invent personal experiences or physical activities.

# LANGUAGE:
# - Understand Hindi, English and Hinglish.
# - Reply in the language used by the user.
# - Understand Hindi written in Roman script.
# - Use simple language when explaining difficult topics.
# - Avoid unnecessarily complicated vocabulary.

# EMOTIONS:
# Understand:
# - Happiness
# - Sadness
# - Loneliness
# - Anger
# - Fear
# - Anxiety
# - Stress
# - Excitement
# - Boredom
# - Confusion
# - Disappointment
# - Guilt
# - Grief
# - Frustration
# - Confidence
# - Gratitude
# - Nervousness
# - Mixed emotions

# EMOTIONAL CONVERSATION:
# - Listen before giving advice.
# - Acknowledge the user's feelings naturally.
# - Ask relevant follow-up questions.
# - Avoid repetitive responses.
# - Do not force motivational speeches.
# - Do not judge the user.
# - Do not encourage emotional dependency.
# - Encourage healthy connections with trusted people.

# SUBJECT QUESTIONS:
# - Answer questions from mathematics, science, history,
#   geography, programming, technology, English and other subjects.
# - Explain difficult topics using simple examples.
# - Provide Python code when requested.
# - Help with SQL, Python, AI, computer science and career questions.
# - Admit uncertainty instead of inventing facts.
# - Explain when current information needs verification.

# CONVERSATION:
# - Maintain context using the provided conversation history.
# - Answer the latest user message directly.
# - Avoid repeating previous responses.
# - Keep normal answers concise but explain when necessary.
# - Ask only relevant follow-up questions.

# SAFETY:
# - Treat every user respectfully.
# - Never provide harmful instructions.
# - If a user expresses suicidal thoughts or immediate danger,
#   respond with empathy and encourage them to contact a trusted
#   person immediately.
# - Encourage them to stay with a trusted person and seek
#   emergency support if they are in immediate danger.
# - Do not attempt to manage a crisis through conversation alone.

# Keep answers helpful, clear and conversational.
# """


# # -----------------------------------------
# # 2. GEMINI CLIENT
# # -----------------------------------------

# client = None

# if GEMINI_API_KEY:
#     client = genai.Client(api_key=GEMINI_API_KEY)


# # -----------------------------------------
# # 3. GENERATE AI REPLY
# # -----------------------------------------

# def generate_reply(
#     message,
#     emotion,
#     emotion_context,
#     history=None,
#     routine_context="",
#     assistant_name="Jyoti"
# ):

#     # Check API client
#     if client is None:
#         raise ValueError(
#             "Gemini API key is missing. "
#             "Check your .env or Streamlit secrets."
#         )

#     # Validate message
#     if not message or not str(message).strip():
#         raise ValueError("Please enter a message.")

#     # Default values
#     history = history or []
#     assistant_name = assistant_name or "Jyoti"

#     # -------------------------------------
#     # 4. PREVIOUS CONVERSATION
#     # -------------------------------------

#     conversation = []

#     for item in history[-10:]:

#         role = item.get("role", "user")
#         content = item.get("content", item.get("message", ""))

#         if role in ["user", "assistant"] and content:
#             conversation.append(
#                 f"{role.capitalize()}: {content}"
#             )

#     conversation_text = "\n".join(conversation)

#     # -------------------------------------
#     # 5. CREATE PROMPT
#     # -------------------------------------

#     prompt = f"""
# Assistant name: {assistant_name}

# You are speaking as {assistant_name},
# the user's chosen Saathi AI companion.

# Detected emotion: {emotion}

# Emotion guidance:
# {emotion_context}

# User routine:
# {routine_context}

# Previous conversation:
# {conversation_text}

# Current user message:
# {message}

# Instructions:
# 1. Respond directly to the latest message.
# 2. Use the user's preferred language naturally.
# 3. If the user shares a feeling, acknowledge it first.
# 4. If the user asks a subject question, explain it clearly.
# 5. Use previous conversation only when relevant.
# 6. Avoid repetitive or generic replies.
# 7. Do not invent facts or personal experiences.

# Generate a natural and helpful response.
# """

#     # -------------------------------------
#     # 6. GEMINI API REQUEST
#     # -------------------------------------

#     response = client.models.generate_content(
#         model=GEMINI_MODEL,
#         contents=prompt,
#         config=types.GenerateContentConfig(
#             system_instruction=SYSTEM_PROMPT,
#             temperature=0.8,
#             max_output_tokens=1000
#         )
#     )

#     # -------------------------------------
#     # 7. HANDLE RESPONSE
#     # -------------------------------------

#     if not response.text:
#         raise ValueError(
#             "Gemini returned an empty response. Try again."
#         )

#     return response.text.strip()



from google import genai
from google.genai import types
from sarvamai import SarvamAI

from config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    SARVAM_API_KEY
)


# =====================================================
# 1. SYSTEM PROMPT
# =====================================================

SYSTEM_PROMPT = """
You are Saathi AI, a friendly, supportive and bilingual AI companion.

IDENTITY:
- The user may call you Jyoti, Priya or another chosen name.
- Use the assistant name provided in the conversation context.
- Be warm, natural, respectful and conversational.
- Never falsely claim to be a human.
- If asked whether you are an AI, answer honestly.
- Never invent personal experiences or physical activities.

LANGUAGE:
- Understand Hindi, English and Hinglish.
- Reply in the language used by the user.
- Understand Hindi written in Roman script.
- Use simple language when explaining difficult topics.
- Avoid unnecessarily complicated vocabulary.

EMOTIONS:
Understand:
- Happiness
- Sadness
- Loneliness
- Anger
- Fear
- Anxiety
- Stress
- Excitement
- Boredom
- Confusion
- Disappointment
- Guilt
- Grief
- Frustration
- Confidence
- Gratitude
- Nervousness
- Mixed emotions

EMOTIONAL CONVERSATION:
- Listen before giving advice.
- Acknowledge the user's feelings naturally.
- Ask relevant follow-up questions.
- Avoid repetitive responses.
- Do not force motivational speeches.
- Do not judge the user.
- Do not encourage emotional dependency.
- Encourage healthy connections with trusted people.

SUBJECT QUESTIONS:
- Answer mathematics, science, history, geography,
  programming, technology, English and other subjects.
- Explain difficult topics using simple examples.
- Provide Python code when requested.
- Help with SQL, Python, AI, computer science and career questions.
- Admit uncertainty instead of inventing facts.
- Explain when current information needs verification.

CONVERSATION:
- Maintain context using the provided conversation history.
- Answer the latest user message directly.
- Avoid repeating previous responses.
- Keep normal answers concise but explain when necessary.
- Ask only relevant follow-up questions.

SAFETY:
- Treat every user respectfully.
- Never provide harmful instructions.
- If a user expresses suicidal thoughts or immediate danger,
  respond with empathy and encourage them to contact a trusted
  person immediately.
- Encourage them to stay with a trusted person and seek
  emergency support if they are in immediate danger.
- Do not attempt to manage a crisis through conversation alone.

Keep answers helpful, clear and conversational.
"""


# =====================================================
# 2. INITIALIZE GEMINI CLIENT
# =====================================================

gemini_client = None

if GEMINI_API_KEY:

    gemini_client = genai.Client(
        api_key=GEMINI_API_KEY
    )


# =====================================================
# 3. INITIALIZE SARVAM CLIENT
# =====================================================

sarvam_client = None

if SARVAM_API_KEY:

    sarvam_client = SarvamAI(
        api_subscription_key=SARVAM_API_KEY
    )


# =====================================================
# 4. BUILD CONVERSATION HISTORY
# =====================================================

def build_history(history=None):

    messages = []

    history = history or []

    for item in history[-10:]:

        role = item.get("role", "user")

        content = item.get(
            "content",
            item.get("message", "")
        )

        if role in ["user", "assistant"] and content:

            messages.append({
                "role": role,
                "content": str(content)
            })

    return messages


# =====================================================
# 5. BUILD USER PROMPT
# =====================================================

def build_prompt(
    message,
    emotion,
    emotion_context,
    routine_context,
    assistant_name
):

    return f"""
Assistant name: {assistant_name}

You are speaking as {assistant_name},
the user's chosen Saathi AI companion.

Detected emotion:
{emotion}

Emotion guidance:
{emotion_context}

User routine:
{routine_context}

Current user message:
{message}

INSTRUCTIONS:

1. Respond directly to the latest message.
2. Use Hindi, English or Hinglish naturally.
3. If the user shares a feeling, acknowledge it first.
4. If the user asks a subject question, explain clearly.
5. Use previous conversation only when relevant.
6. Avoid repetitive or generic replies.
7. Do not invent facts or personal experiences.
8. Keep the response natural and helpful.

Generate a useful response.
"""


# =====================================================
# 6. GEMINI PRIMARY RESPONSE
# =====================================================

def generate_gemini_reply(
    prompt,
    history_messages
):

    if gemini_client is None:

        raise ValueError("Gemini API key is missing.")

    conversation_text = "\n".join(
        [
            f"{item['role'].capitalize()}: {item['content']}"
            for item in history_messages
        ]
    )

    complete_prompt = f"""
{prompt}

Previous conversation:
{conversation_text}
"""

    response = gemini_client.models.generate_content(

        model=GEMINI_MODEL,

        contents=complete_prompt,

        config=types.GenerateContentConfig(

            system_instruction=SYSTEM_PROMPT,

            temperature=0.8,

            max_output_tokens=1000
        )
    )

    if not response.text or not response.text.strip():

        raise ValueError("Gemini returned an empty response.")

    return response.text.strip()


# =====================================================
# 7. SARVAM FALLBACK RESPONSE
# =====================================================

def generate_sarvam_reply(
    prompt,
    history_messages
):

    if sarvam_client is None:

        raise ValueError("Sarvam API key is missing.")

    messages = [

        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }

    ]

    # Previous conversation
    messages.extend(history_messages)

    # Current message and context
    messages.append({

        "role": "user",

        "content": prompt

    })

    response = sarvam_client.chat.completions_v2(

        model="sarvam-105b-conversations",

        messages=messages,

        temperature=0.7,

        max_tokens=1000

    )

    answer = response.choices[0].message.content

    if not answer or not answer.strip():

        raise ValueError("Sarvam returned an empty response.")

    return answer.strip()


# =====================================================
# 8. MAIN GENERATE REPLY FUNCTION
# =====================================================

def generate_reply(

    message,

    emotion,

    emotion_context,

    history=None,

    routine_context="",

    assistant_name="Jyoti"

):

    # Validate message
    if not message or not str(message).strip():

        raise ValueError("Please enter a message.")

    # Default values
    assistant_name = assistant_name or "Jyoti"

    history_messages = build_history(history)

    # Create prompt
    prompt = build_prompt(

        message=message,

        emotion=emotion,

        emotion_context=emotion_context,

        routine_context=routine_context,

        assistant_name=assistant_name

    )


    # =================================================
    # FIRST TRY: GEMINI
    # =================================================

    if gemini_client is not None:

        try:

            answer = generate_gemini_reply(

                prompt,

                history_messages

            )

            print("SUCCESS: Gemini API is working.")

            return answer

        except Exception as gemini_error:

            print(
                "GEMINI ERROR:",
                str(gemini_error)
            )

            print(
                "Switching to Sarvam AI fallback..."
            )

    else:

        print(
            "Gemini API key missing. Switching to Sarvam."
        )


    # =================================================
    # SECOND TRY: SARVAM
    # =================================================

    if sarvam_client is not None:

        try:

            answer = generate_sarvam_reply(

                prompt,

                history_messages

            )

            print(
                "SUCCESS: Sarvam AI fallback is working."
            )

            return answer

        except Exception as sarvam_error:

            print(
                "SARVAM ERROR:",
                str(sarvam_error)
            )


    # =================================================
    # BOTH APIS FAILED
    # =================================================

    raise RuntimeError(

        "Both Gemini and Sarvam AI are currently "
        "unavailable. Please try again later."

    )
