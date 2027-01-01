import shutil
from datetime import datetime
from config import PROJECTS_DIR, BACKUPS_DIR

def backup_project(project_id):
    source = PROJECTS_DIR / project_id

    if not source.exists():
        raise FileNotFoundError("Proje bulunamadı.")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    destination = BACKUPS_DIR / f"{project_id}_{timestamp}"

    shutil.copytree(source, destination)

    return destination
