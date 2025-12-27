from models.llm import ask_llm

def generate_feedback(score, responses):
    prompt = f"""
    Score: {score}
    Responses: {responses}

    Provide constructive feedback and improvement tips.
    """
    return ask_llm(prompt)
