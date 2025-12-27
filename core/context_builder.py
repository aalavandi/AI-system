def build_context(screen_text, speech_text, history):
    context = f"""
You are an AI technical interviewer.

SCREEN CONTENT:
{screen_text}

STUDENT EXPLANATION:
{speech_text}

PREVIOUS INTERVIEW HISTORY:
{history}

Your task:
- Ask ONE clear, technical follow-up question
- Base it on weak areas or unexplained parts
- Avoid repeating previous questions
"""
    return context
