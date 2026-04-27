from openai import OpenAI
from app.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)

def get_embedding(text: str):
    return client.embeddings.create(
        model=settings.EMBEDDING_MODEL,
        input=text
    ).data[0].embedding
