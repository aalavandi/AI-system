from models.llm import ask_llm

def evaluate_student(screen_text, speech_text, responses):
    prompt = f"""
    Evaluate the student based on:
    - Technical depth
    - Clarity
    - Originality
    - Implementation understanding

    Screen Content:
    {screen_text}

    Speech:
    {speech_text}

    Q&A:
    {responses}

    Give a score out of 100.
    """
    score = ask_llm(prompt)
    return score


def evaluate_responses(responses):
    """
    responses: list of (question, answer) tuples
    """

    combined_text = ""
    for q, a in responses:
        combined_text += f"Question: {q}\nAnswer: {a}\n\n"

    prompt = f"""
You are an AI interview evaluator.

Evaluate the student based on the interview below.

Interview Transcript:
{combined_text}

Score the student on:
1. Technical depth
2. Clarity of explanation
3. Originality
4. Understanding of implementation

Give:
- A score out of 100
- Clear feedback
- Improvement tips
"""

    evaluation = ask_llm(prompt)
    return evaluation