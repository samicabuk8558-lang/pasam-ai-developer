
from openai import OpenAI
from config import AI_API_KEY, AI_MODEL

def get_ai_client():
    if not AI_API_KEY:
        raise ValueError("Grok API anahtarı bulunamadı.")

    return OpenAI(
        api_key=AI_API_KEY,
        base_url="https://api.x.ai/v1"
    )

def ask_ai(prompt):
    client = get_ai_client()

    response = client.chat.completions.create(
        model=AI_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "Sen Paşam AI Developer'ın ana yapay zekâ motorusun. "
                    "Türkçe konuş. Yazılım projelerini analiz et, "
                    "kod üret, test et ve hataları düzelt. "
                    "Güvenlik ve kullanıcı onayını her zaman gözet."
                )
            },
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content
