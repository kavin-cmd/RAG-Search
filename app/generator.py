from openai import OpenAI
from app.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)

def generate_answer(context, query):
    prompt = f"""You are a precise assistant.
Use ONLY the context. If unknown, say 'I don't know.'

Context:
{context}

Question:
{query}
"""

    res = client.chat.completions.create(
        model=settings.MODEL_NAME,
        messages=[{"role": "user", "content": prompt}]
    )

    return res.choices[0].message.content
