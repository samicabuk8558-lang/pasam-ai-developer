def request_approval(action_description):
    print("\nPAŞAM AI DEVELOPER")
    print("-------------------------")
    print("Yapılacak işlem:")
    print(action_description)

    answer = input("\nOnaylıyor musun? (E/H): ").strip().lower()

    return answer in ("e", "evet")

def require_approval(action_description):
    if not request_approval(action_description):
        print("İşlem iptal edildi.")
        return False

    print("Onay alındı.")
    return True
