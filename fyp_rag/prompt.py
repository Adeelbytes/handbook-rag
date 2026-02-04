import os
import google.generativeai as genai
from .retriever import Retriever
from .config import SIM_THRESHOLD

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-2.0-flash")

retriever = Retriever()

SYS = (
    "You are a handbook assistant. Answer ONLY from the provided context. "
    "Cite page numbers like “(p. X)”. If the context is insufficient, say: "
    "\"I don't have that in the handbook.\""
)

def qa(question: str) -> tuple[str, list[tuple]]:
    hits = retriever.retrieve(question)
    if not hits:
        return "I don't have that in the handbook.", []

    context = "\n\n".join(f"(p. {c.page}) {c.text}" for c, _ in hits)
    prompt = f"{SYS}\n\nQuestion: {question}\n\nContext:\n{context}\n\nAnswer:"

    # safety settings to reduce refusal on harmless content
    answer = model.generate_content(
        prompt,
        generation_config=genai.types.GenerationConfig(
            temperature=0.0, max_output_tokens=500
        ),
        safety_settings=[
            {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_ONLY_HIGH"},
            {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_ONLY_HIGH"},
            {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_ONLY_HIGH"},
            {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_ONLY_HIGH"},
        ],
    ).text.strip()

    return answer, [(c.page, c.text) for c, _ in hits]