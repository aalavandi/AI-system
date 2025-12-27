# 🎤 AI-Driven Automated Interviewer for Project Presentations

## 📌 Overview
This project implements an **AI-powered automated technical interviewer** that listens to a student presenting a project (screen + speech), analyzes the content in real time, asks **adaptive follow-up questions**, and generates a **score and feedback report**.

The system is designed for **project evaluations, hackathons, and technical interviews**.

---

## 🎯 Objective
Build an AI system that:
- Observes the student’s **screen presentation**
- Listens to the student’s **spoken explanation**
- Conducts a **dynamic, adaptive interview**
- Evaluates the student on technical and communication skills

---

## 🚀 Key Features

### 1️⃣ Presentation Understanding
- 📸 **Screen Capture / Upload**
  - OCR extracts text from slides, UI, or code screenshots
- 🎙️ **Speech Input**
  - Audio is transcribed using Speech-to-Text (STT)
- 🔍 **Content Analysis**
  - Analyzes code snippets, diagrams, and UI text

---

### 2️⃣ Dynamic Interviewing
- 🤖 Generates **context-aware interview questions**
- 🔁 Asks **follow-up questions** based on:
  - Screen content
  - Student’s previous answers
- 🧠 Maintains **interview memory** for adaptive questioning

---

### 3️⃣ Evaluation & Feedback
The student is scored on:
- **Technical Depth**
- **Clarity of Explanation**
- **Originality**
- **Understanding of Implementation**

A detailed **feedback report** is generated at the end.

---

## 🧱 Project Architecture

```
ai_interview/
│
├── app.py
├── api.py
├── frontend.py
│
├── core/
│   ├── screen_capture.py
│   ├── ocr.py
│   ├── speech_to_text.py
│   ├── question_generator.py
│   ├── evaluator.py
│
├── models/
│   ├── llm.py
│
├── utils/
│   ├── audio_utils.py
│   ├── text_utils.py
│   ├── timer.py
│
├── requirements.txt
└── README.md
```

---

## ▶️ Running the Project

```bash
pip install -r requirements.txt
uvicorn api:app --reload
streamlit run frontend.py
```

---

## 🛠 Technologies Used
- Python
- FastAPI
- Streamlit
- OCR (Tesseract)
- Speech-to-Text (Whisper / SpeechRecognition)
- OpenAI API

---

## 📄 License
MIT License
