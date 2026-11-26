import os
from pathlib import Path
from dotenv import load_dotenv
import requests

# -----------------------------
# LOAD ENVIRONMENT VARIABLES
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY")
WHISPER_MODEL = os.getenv("WHISPER_MODEL", "small")

_model = None


# -----------------------------
# WHISPER (ENGLISH)
# -----------------------------
def load_model():
    global _model

    if _model is None:
        print(f"Loading Whisper model: {WHISPER_MODEL} ...")

        import whisper
        _model = whisper.load_model(WHISPER_MODEL)

        print("Whisper model loaded.")

    return _model


def transcribe_chunk_whisper(chunk_path: str) -> str:
    model = load_model()

    result = model.transcribe(chunk_path, task="transcribe")

    return result["text"].strip()


# -----------------------------
# DEEPGRAM (HINGLISH / HINDI)
# -----------------------------
def transcribe_chunk_deepgram(chunk_path: str) -> str:

    if not DEEPGRAM_API_KEY:
        raise RuntimeError(
            "DEEPGRAM_API_KEY is missing in your .env file."
        )

    url = "https://api.deepgram.com/v1/listen"

    params = {
        "model": "nova-3",
        "language": "hi",
        "smart_format": "true",
        "punctuate": "true",
    }

    headers = {
        "Authorization": f"Token {DEEPGRAM_API_KEY}",
        "Content-Type": "audio/wav",
    }

    print("Uploading audio to Deepgram...")

    with open(chunk_path, "rb") as audio_file:

        response = requests.post(
            url,
            params=params,
            headers=headers,
            data=audio_file,
            timeout=(30, 300),
        )

    if response.status_code != 200:
        print("Deepgram Error:", response.text)
        response.raise_for_status()

    result = response.json()

    transcript = (
        result["results"]["channels"][0]["alternatives"][0]["transcript"]
    )

    print("Deepgram transcription successful!")

    return transcript.strip()


# -----------------------------
# TRANSCRIPTION ROUTER
# -----------------------------
def transcribe_chunk(chunk_path: str, language: str = "english") -> str:

    if language.lower() == "hinglish":
        return transcribe_chunk_deepgram(chunk_path)

    return transcribe_chunk_whisper(chunk_path)


# -----------------------------
# TRANSCRIBE ALL CHUNKS
# -----------------------------
def transcribe_all(chunks: list, language: str = "english") -> str:

    full_transcript = ""

    engine = (
        "Deepgram Nova-3"
        if language.lower() == "hinglish"
        else "Whisper"
    )

    print(f"Using {engine} for transcription.")

    for i, chunk in enumerate(chunks):

        print(f"Transcribing chunk {i + 1}/{len(chunks)}...")

        text = transcribe_chunk(chunk, language=language)

        full_transcript += text + " "

    print("Transcription complete.")

    return full_transcript.strip()