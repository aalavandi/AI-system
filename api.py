from fastapi import FastAPI, File, UploadFile, Form,Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from core.question_generator import generate_questions
from core.evaluator import evaluate_student, evaluate_responses
from core.screen_capture import capture_screen_from_file
from core.speech_to_text import transcribe_audio_file


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Step 1: Generate questions
@app.post("/generate_questions")
async def get_questions(
    screen: UploadFile = File(None),
    audio: UploadFile = File(None),
    explanation: str = Form("")
):
    screen_text = ""
    speech_text = ""

    if screen:
        screen_bytes = await screen.read()
        screen_text = capture_screen_from_file(screen_bytes)

    if audio:
        audio_bytes = await audio.read()
        speech_text = transcribe_audio_file(audio_bytes)
    elif explanation:
        speech_text = explanation

    questions = generate_questions(screen_text, speech_text)

    return JSONResponse({
        "screen_text": screen_text,
        "speech_text": speech_text,
        "questions": questions
    })

# Step 2: Evaluate answers
"""
@app.post("/evaluate")
async def evaluate(
    screen_text: str = Form(...),
    speech_text: str = Form(...),
    questions: list = Form(...),
    answers: list = Form(...)
):
    # Combine question-answer pairs
    responses = list(zip(questions, answers))
    evaluation = evaluate_responses(responses)
    return JSONResponse({"evaluation": evaluation})"""

async def evaluate(request: Request):
    data = await request.json()
    screen_text = data.get("screen_text", "")
    speech_text = data.get("speech_text", "")
    questions = data.get("questions", [])
    answers = data.get("answers", [])

    responses = list(zip(questions, answers))
    evaluation_text = evaluate_responses(responses)

    return JSONResponse({"evaluation": evaluation_text})