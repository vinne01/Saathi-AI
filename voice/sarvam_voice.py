import io
import base64
import requests
from sarvamai import SarvamAI

from config import SARVAM_API_KEY

sarvam = None

if SARVAM_API_KEY:
    sarvam = SarvamAI(
        api_subscription_key=SARVAM_API_KEY
    )


# def speech_to_text(audio_file):

#     if sarvam is None:
#         raise ValueError("Sarvam API key is missing.")

#     audio_file.seek(0)

#     result = sarvam.speech_to_text.transcribe(
#         file=audio_file,
#         model="saaras:v4",
#         mode="transcribe"
#     )

#     return result.transcript


def speech_to_text(audio_file):

    if not SARVAM_API_KEY:
        raise ValueError("Sarvam API key is missing.")

    audio_bytes = audio_file.getvalue()

    if not audio_bytes:
        raise ValueError("Audio recording is empty.")

    print("Original audio type:", audio_file.type)
    print("Original audio name:", audio_file.name)
    print("Audio size:", len(audio_bytes))

    headers = {
        "api-subscription-key": SARVAM_API_KEY
    }

    files = {
        "file": (
            "recording.wav",
            audio_bytes,
            "audio/wav"
        )
    }

    data = {
        "model": "saaras:v4",
        "mode": "transcribe"
    }

    response = requests.post(
        "https://api.sarvam.ai/speech-to-text",
        headers=headers,
        files=files,
        data=data,
        timeout=60
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"Sarvam STT Error {response.status_code}: "
            f"{response.text}"
        )

    result = response.json()

    return result.get("transcript", "")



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
