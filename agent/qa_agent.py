from agent.memory import load_doc
from agent.gemini_client import ask_gemini


def answer_question(question):
    document = load_doc()

    prompt = f"""
You are a helpful assistant.

Answer the question ONLY using the document below.

Document:
{document}

Question:
{question}

If answer not found, say "Not available in document".
"""

    return ask_gemini(prompt)