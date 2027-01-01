import subprocess
from pathlib import Path

def build_android_project(project_path):
    project_path = Path(project_path)
    gradlew = project_path / "gradlew"

    if not gradlew.exists():
        return {
            "success": False,
            "message": "Gradle derleme dosyası bulunamadı."
        }

    result = subprocess.run(
        [str(gradlew), "assembleDebug"],
        cwd=project_path,
        capture_output=True,
        text=True
    )

    apk = project_path / "app/build/outputs/apk/debug/app-debug.apk"

    return {
        "success": result.returncode == 0 and apk.exists(),
        "apk_path": str(apk) if apk.exists() else None,
        "output": result.stdout + result.stderr
    }
