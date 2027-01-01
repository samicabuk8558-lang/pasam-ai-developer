
import json
from pathlib import Path, PurePosixPath

from config import PROJECTS_DIR
from ai_engine import ask_ai
from approval import require_approval

MAX_FILES = 30
MAX_FILE_SIZE = 150_000

ALLOWED_EXTENSIONS = {
    ".java", ".kt", ".xml", ".gradle", ".kts",
    ".py", ".json", ".md", ".txt", ".properties",
    ".yml", ".yaml", ".toml", ".pro", ".sh",
    ".html", ".css", ".js", ".ts", ".sql"
}

FORBIDDEN_NAMES = {
    ".env", "id_rsa", "id_ed25519",
    "credentials.json"
}


def get_project_folder(project_id):
    root = PROJECTS_DIR.resolve()
    folder = (PROJECTS_DIR / project_id).resolve()

    try:
        folder.relative_to(root)
    except ValueError:
        raise ValueError("Geçersiz proje yolu.")

    if not folder.is_dir():
        raise FileNotFoundError("Proje klasörü bulunamadı.")

    return folder


def parse_ai_response(response):
    response = response.strip()

    if response.startswith("```"):
        lines = response.splitlines()
        response = "\n".join(
            line for line in lines
            if not line.strip().startswith("```")
        )

    data = json.loads(response)

    if not isinstance(data, dict):
        raise ValueError("Yapay zekâ yanıtı geçersiz.")

    files = data.get("files")

    if not isinstance(files, list) or not files:
        raise ValueError("Üretilecek dosya bulunamadı.")

    if len(files) > MAX_FILES:
        raise ValueError("Dosya sayısı sınırı aşıldı.")

    return files


def validate_file(folder, item):
    if not isinstance(item, dict):
        raise ValueError("Dosya bilgisi geçersiz.")

    relative_path = item.get("path")
    content = item.get("content")

    if not isinstance(relative_path, str):
        raise ValueError("Dosya yolu geçersiz.")

    if not isinstance(content, str):
        raise ValueError("Dosya içeriği geçersiz.")

    if "\\" in relative_path:
        raise ValueError("Geçersiz dosya yolu.")

    path = PurePosixPath(relative_path)

    if path.is_absolute() or ".." in path.parts:
        raise ValueError("Güvenli olmayan dosya yolu.")

    if not path.parts or path.name in FORBIDDEN_NAMES:
        raise ValueError("İzin verilmeyen dosya.")

    if path.suffix.lower() not in ALLOWED_EXTENSIONS:
        raise ValueError("İzin verilmeyen dosya uzantısı.")

    if len(content.encode("utf-8")) > MAX_FILE_SIZE:
        raise ValueError("Dosya boyutu sınırı aşıldı.")

    target = (folder / relative_path).resolve()

    try:
        target.relative_to(folder.resolve())
    except ValueError:
        raise ValueError("Proje dışına dosya yazılamaz.")

    return target, content


def generate_project_files(project_id, request):
    folder = get_project_folder(project_id)

    prompt = f"""
Sen Paşam AI Developer'ın kod üretim motorusun.

İstenen görev:
{request}

Yalnızca geçerli JSON döndür.
Markdown veya açıklama ekleme.

Format:
{{
  "files": [
    {{
      "path": "örnek/dosya.py",
      "content": "dosyanın tam kodu"
    }}
  ]
}}

Kurallar:
- Dosyaların tam içeriğini üret.
- Gizli anahtar veya parola üretme.
- Proje dışına dosya yazılmasını isteme.
- Var olan dosyaları değiştirme talimatı verme.
- Dosya yollarında üst klasöre çıkma.
"""

    print("Grok kod üretiyor...")

    response = ask_ai(prompt)
    files = parse_ai_response(response)

    validated = []
    for item in files:
        target, content = validate_file(folder, item)

        if target.exists():
            print("Mevcut dosya atlandı:", item["path"])
            continue

        validated.append((target, content, item["path"]))

    if not validated:
        print("Yeni dosya oluşturulmadı.")
        return

    print("\nOluşturulacak dosyalar:")
    for _, _, relative_path in validated:
        print("-", relative_path)

    if not require_approval("Bu dosyaların projeye yazılması"):
        print("İşlem iptal edildi.")
        return

    for target, content, relative_path in validated:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        print("Oluşturuldu:", relative_path)

    print("\nKod üretimi tamamlandı.")
