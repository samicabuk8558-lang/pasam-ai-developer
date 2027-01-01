from pathlib import Path
from datetime import datetime

PROJECT_DIR = Path("projects")
BACKUP_DIR = Path("backups")

def prepare_system():
    PROJECT_DIR.mkdir(exist_ok=True)
    BACKUP_DIR.mkdir(exist_ok=True)
    print("PAŞAM AI DEVELOPER")
    print("Yazılım fabrikası başlatılıyor...")
    print("Tarih:", datetime.now().strftime("%d.%m.%Y %H:%M"))

def create_project():
    name = input("\nProje adını yaz: ").strip()

    if not name:
        print("Proje adı boş olamaz.")
        return

    folder = PROJECT_DIR / name.replace(" ", "_")
    folder.mkdir(parents=True, exist_ok=True)

    (folder / "project.txt").write_text(
        f"Proje: {name}\nDurum: Planlama bekliyor\n",
        encoding="utf-8"
    )

    print(f"Proje klasörü oluşturuldu: {folder}")

if __name__ == "__main__":
    prepare_system()
    create_project()
