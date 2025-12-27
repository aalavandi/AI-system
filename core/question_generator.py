from models.llm import ask_llm

def generate_questions(screen_text, speech_text):
    prompt = f"""
    A student is presenting a project.

    Screen content:
    {screen_text}

    Student explanation:
    {speech_text}

    Generate 3 technical interview questions based on this.
    """
    response = ask_llm(prompt)
    return response.split("\n")
