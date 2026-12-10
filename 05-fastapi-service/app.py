import re

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Text Analysis API")


class TextRequest(BaseModel):
    text: str = Field(min_length=1)


class TextAnalysis(BaseModel):
    characters: int
    words: int
    sentences: int
    average_word_length: float


@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post(
    "/analyze",
    response_model=TextAnalysis,
    summary="Analyze submitted text",  # NOTE: Defaults to the function name, formatted as a title. 
)
def analyze_text(request: TextRequest):
    text = request.text.strip()

    words = text.split()
    sentences = [
        sentence
        for sentence in re.split(r"[.!?]+", text)
        if sentence.strip()
    ]

    average_word_length = (
        sum(len(word) for word in words) / len(words)
        if words
        else 0
    )

    return TextAnalysis(
        characters=len(text),
        words=len(words),
        sentences=len(sentences),
        average_word_length=round(average_word_length, 2),
    )