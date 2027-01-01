
from ai_engine import ask_ai

if __name__ == "__main__":
    print("Grok bağlantısı test ediliyor...")

    answer = ask_ai(
        "Paşam AI Developer bağlantı testi. "
        "Bağlantı başarılıysa Türkçe olarak kısa cevap ver."
    )

    print("\nGROK CEVABI:")
    print(answer)
    print("\nTEST BAŞARILI")
