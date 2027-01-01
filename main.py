
from datetime import datetime

from config import PROJECTS_DIR, BACKUPS_DIR, APP_NAME
from ai_engine import ask_ai
from project_manager import create_project, list_projects
from approval import require_approval
from backup_manager import backup_project
from coder_engine import generate_project_files


def prepare_system():
    PROJECTS_DIR.mkdir(exist_ok=True)
    BACKUPS_DIR.mkdir(exist_ok=True)

    print("\n================================")
    print(APP_NAME)
    print("Yazılım fabrikası başlatılıyor...")
    print(datetime.now().strftime("%d.%m.%Y %H:%M"))
    print("================================")


def new_project():
    name = input("\nProje adı: ").strip()
    description = input("Proje açıklaması: ").strip()

    if not name or not description:
        print("Proje adı ve açıklaması gerekli.")
        return

    print("\nProje kaydediliyor...")
    project = create_project(name, description)

    print("\nYapay zekâ proje analizi hazırlanıyor...")

    try:
        analysis = ask_ai(
            "Aşağıdaki yazılım projesini analiz et. "
            "Teknik plan, gerekli teknolojiler, tahmini süre, "
            "riskler ve maliyet oluştur. Henüz kod yazma.\n\n"
            f"Proje: {name}\nAçıklama: {description}"
        )
    except Exception as error:
        print("\nYapay zekâ bağlantısı kurulamadı:", error)
        print("Proje kaydedildi ancak analiz tamamlanamadı.")
        return

    folder = PROJECTS_DIR / project["id"]

    (folder / "analysis.md").write_text(
        analysis,
        encoding="utf-8"
    )

    print("\n======= PROJE ANALİZİ =======")
    print(analysis)

    if require_approval("Bu projenin geliştirme aşamasına geçilmesi"):
        (folder / "status.txt").write_text(
            "Geliştirme onaylandı.",
            encoding="utf-8"
        )
        print("Onay kaydedildi.")
    else:
        (folder / "status.txt").write_text(
            "Onay bekliyor.",
            encoding="utf-8"
        )

    try:
        backup = backup_project(project["id"])
        print("Yedek oluşturuldu:", backup)
    except Exception as error:
        print("Yedekleme hatası:", error)


def show_projects():
    projects = list_projects()

    print("\n======= PROJELER =======")

    if not projects:
        print("Henüz proje yok.")
        return

    for project in projects:
        print(
            project["id"],
            "-",
            project["name"],
            "-",
            project["status"]
        )


def generate_code_menu():
    projects = list_projects()

    if not projects:
        print("Önce bir proje oluşturmalısın.")
        return

    print("\n======= KOD ÜRETİMİ =======")

    for project in projects:
        print(
            project["id"],
            "-",
            project["name"]
        )

    project_id = input("\nProje ID: ").strip()
    request = input("Geliştirme isteğin: ").strip()

    if not project_id or not request:
        print("Proje ID ve geliştirme isteği gerekli.")
        return

    try:
        generate_project_files(project_id, request)
    except Exception as error:
        print("Kod üretim hatası:", error)


def main():
    prepare_system()

    while True:
        print("\n1. Yeni proje")
        print("2. Projeleri listele")
        print("3. Kod üret")
        print("4. Çıkış")

        choice = input("\nSeçimin: ").strip()

        if choice == "1":
            new_project()
        elif choice == "2":
            show_projects()
        elif choice == "3":
            generate_code_menu()
        elif choice == "4":
            print("Paşam AI Developer kapatılıyor.")
            break
        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
    main()
