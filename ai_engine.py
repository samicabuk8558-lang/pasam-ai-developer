from openai import OpenAI
from config import AI_API_KEY, AI_MODEL

def get_ai_client():
    if not AI_API_KEY:
        raise ValueError("Yapay zekâ API anahtarı tanımlanmamış.")

    return OpenAI(
        api_key=AI_API_KEY,
        base_url="https://api.groq.com/openai/v1"
    )

def ask_ai(prompt):
    if not AI_MODEL:
        raise ValueError("Yapay zekâ modeli tanımlanmamış.")

    client = get_ai_client()

    response = client.chat.completions.create(
        model=AI_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "Sen Paşam AI Developer'sın. "
                    "Yazılım projelerini analiz eden, "
                    "planlayan ve kod geliştiren bir asistansın. "
                    "Türkçe ve açık cevap ver."
                )
            },
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content
