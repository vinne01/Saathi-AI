
import base64
from sarvamai import SarvamAI

from config import SARVAM_API_KEY

sarvam = None

if SARVAM_API_KEY:
    sarvam = SarvamAI(
        api_subscription_key=SARVAM_API_KEY
    )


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
