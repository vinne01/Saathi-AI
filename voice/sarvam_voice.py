import io
import base64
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

    if sarvam is None:
        raise ValueError("Sarvam API key is missing.")

    # Read original audio bytes
    audio_bytes = audio_file.getvalue()

    if not audio_bytes:
        raise ValueError("Audio recording is empty.")

    # Create a new file-like object with WAV filename
    audio_buffer = io.BytesIO(audio_bytes)
    audio_buffer.name = "recording.wav"

    # Send audio to Sarvam
    result = sarvam.speech_to_text.transcribe(
        file=audio_buffer,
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
