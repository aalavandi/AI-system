import re

def clean_text(text: str):
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\w\s]", "", text)
    return text.strip()

def split_sentences(text: str):
    return re.split(r"[.!?]", text)

def keyword_match(text, keywords):
    text = clean_text(text)
    return any(keyword.lower() in text for keyword in keywords)
