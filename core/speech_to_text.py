# core/speech_to_text.py
import io
import tempfile
from pydub import AudioSegment
import speech_recognition as sr

def transcribe_audio_file(audio_bytes):
    """
    Accepts uploaded audio bytes (wav/mp3) and returns transcribed text.
    """
    # Convert bytes to a temporary WAV file for speech recognition
    audio = AudioSegment.from_file(io.BytesIO(audio_bytes))
    with tempfile.NamedTemporaryFile(suffix=".wav") as temp_wav:
        audio.export(temp_wav.name, format="wav")
        r = sr.Recognizer()
        with sr.AudioFile(temp_wav.name) as source:
            audio_data = r.record(source)
            try:
                text = r.recognize_google(audio_data)
            except sr.UnknownValueError:
                text = ""
            except sr.RequestError:
                text = ""
    return text
