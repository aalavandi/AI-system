import streamlit as st
import requests
from streamlit_webrtc import webrtc_streamer, AudioProcessorBase, WebRtcMode
import queue
import numpy as np
import tempfile
from pydub import AudioSegment
import speech_recognition as sr
import time

st.set_page_config(page_title="🎤 AI Automated Interviewer")
st.title("🎤 AI Automated Interviewer")

# -----------------------------
# Upload project inputs
# -----------------------------
screen = st.file_uploader("Upload Screen Screenshot", type=["png", "jpg", "jpeg"])
audio = st.file_uploader("Upload Speech Audio (WAV/MP3)", type=["wav", "mp3"])
explanation = st.text_area("Explain your project (fallback if audio is not used)")

# -----------------------------
# Session state initialization
# -----------------------------
for key, default in [
    ("questions", []),
    ("answers", []),
    ("current_q", 0),
    ("screen_text", ""),
    ("speech_text", ""),
    ("mic_started", False),
    ("recording", False),
    ("record_start_time", 0),
]:
    if key not in st.session_state:
        st.session_state[key] = default

# -----------------------------
# Generate Questions from backend
# -----------------------------
if st.button("Start Interview"):
    files = {}
    if screen:
        files["screen"] = screen
    if audio:
        files["audio"] = audio

    data = {"explanation": explanation}

    response = requests.post(
        "http://127.0.0.1:8000/generate_questions",
        files=files,
        data=data
    )

    result = response.json()
    st.session_state.screen_text = result.get("screen_text", "")
    st.session_state.speech_text = result.get("speech_text", "")
    st.session_state.questions = result.get("questions", [])
    st.session_state.current_q = 0
    st.session_state.answers = []

# -----------------------------
# Display extracted info
# -----------------------------
if st.session_state.questions:
    st.subheader("📄 Extracted Screen Content")
    st.text(st.session_state.screen_text)

    st.subheader("🗣️ Transcribed Speech")
    st.text(st.session_state.speech_text)

    # -----------------------------
    # WebRTC Mic Setup
    # -----------------------------
    audio_queue = queue.Queue()

    class AudioProcessor(AudioProcessorBase):
        def recv(self, frame):
            audio = frame.to_ndarray()
            audio_queue.put(audio)
            return frame

    if not st.session_state.mic_started:
        webrtc_streamer(
            key="mic",
            mode=WebRtcMode.SENDONLY,
            audio_processor_factory=AudioProcessor,
            media_stream_constraints={"audio": True, "video": False},
        )
        st.session_state.mic_started = True

    # -----------------------------
    # One-by-one Question Display
    # -----------------------------
    q_index = st.session_state.current_q

    if q_index < len(st.session_state.questions):
        st.write(f"**Question {q_index + 1}:** {st.session_state.questions[q_index]}")

        # Start Recording button
        if not st.session_state.recording:
            if st.button("Start Recording"):
                st.session_state.recording = True
                st.session_state.record_start_time = time.time()
                st.info("Recording... Speak now (max 2 minutes)")

        # Recording timer
        if st.session_state.recording:
            elapsed = time.time() - st.session_state.record_start_time
            if elapsed >= 120:  # 2 minutes max
                st.session_state.recording = False
                st.success("Max recording time reached. Click 'Next Question'.")
            else:
                st.info(f"Recording... {int(elapsed)} sec elapsed (max 120 sec)")

        # Next Question button
        if st.button("Next Question"):
            # Collect audio frames
            frames = []
            while not audio_queue.empty():
                frames.append(audio_queue.get())

            if frames:
                audio_data = np.concatenate(frames, axis=0)
                with tempfile.NamedTemporaryFile(suffix=".wav") as tmp:
                    audio_segment = AudioSegment(
                        audio_data.tobytes(),
                        frame_rate=16000,
                        sample_width=audio_data.dtype.itemsize,
                        channels=1
                    )
                    audio_segment.export(tmp.name, format="wav")

                    # Transcribe
                    r = sr.Recognizer()
                    with sr.AudioFile(tmp.name) as source:
                        audio_recorded = r.record(source)
                        try:
                            text = r.recognize_google(audio_recorded)
                        except:
                            text = ""

                    st.session_state.answers.append(text)

            st.session_state.recording = False
            st.session_state.current_q += 1

    # -----------------------------
    # Automatic Evaluation
    # -----------------------------
    if st.session_state.current_q >= len(st.session_state.questions) and st.session_state.questions:
        st.success("✅ All questions answered. Evaluating...")
        eval_response = requests.post(
            "http://127.0.0.1:8000/evaluate",
            json={
                "screen_text": st.session_state.screen_text,
                "speech_text": st.session_state.speech_text,
                "questions": st.session_state.questions,
                "answers": st.session_state.answers
            }
        )
        eval_json = eval_response.json()
        st.subheader("📊 Evaluation")
        st.write(eval_json.get("evaluation", "No evaluation returned."))
