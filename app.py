from core.screen_capture import capture_screen
from core.speech_to_text import listen_and_transcribe
from core.question_generator import generate_questions
from core.evaluator import evaluate_responses
from utils.audio_utils import listen_to_speech
from utils.audio_utils import listen_to_speech

def run_interview():
    print("🎤 Interview Started...\n")

    # STEP 1: Capture and understand presentation screen
    print("🖥️ Capturing screen and extracting content...")
    screen_text = capture_screen()
    print("\n📄 Extracted Screen Content:")
    #print(screen_text if screen_text else "No readable text detected.")
    if isinstance(screen_text, str) and screen_text.strip():
        print(screen_text)
    else:
        print("No readable text detected.")


    # STEP 2: Get student explanation (speech or typed fallback)
    try:
        print("\n🎙️ Listening to student explanation...")
        speech_text = listen_and_transcribe()
    except:
        #speech_text = input("\n🗣️ Type your response: ")
        speech_text = listen_to_speech()


    print("\n🧠 Student Explanation:")
    print(speech_text)

    # STEP 3: Generate adaptive interview questions
    print("\n🤖 Generating interview questions...\n")
    questions = generate_questions(screen_text, speech_text)

    responses = []

    for q in questions:
        print(f"🤖 Question: {q}")
        answer = input("🗣️ Type your response: ")
        responses.append((q, answer))

    # STEP 4: Evaluate performance
    print("\n📊 Evaluating performance...\n")
    report = evaluate_responses(responses)

    print("📊 Final Score & Feedback")
    print(report)


if __name__ == "__main__":
    run_interview()
