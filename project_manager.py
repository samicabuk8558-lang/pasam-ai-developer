import json
from pathlib import Path
from datetime import datetime
from config import PROJECTS_DIR

def create_project(name, description):
    project_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    folder = PROJECTS_DIR / project_id
    folder.mkdir(parents=True, exist_ok=True)

    data = {
        "id": project_id,
        "name": name,
        "description": description,
        "status": "planlama",
        "created_at": datetime.now().isoformat()
    }

    (folder / "project.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    return data

def list_projects():
    projects = []

    if not PROJECTS_DIR.exists():
        return projects

    for file in PROJECTS_DIR.glob("*/project.json"):
        try:
            projects.append(
                json.loads(file.read_text(encoding="utf-8"))
            )
        except (OSError, json.JSONDecodeError):
            continue

    return projects
