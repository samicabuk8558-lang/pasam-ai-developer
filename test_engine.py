import subprocess
import sys

def run_tests(project_path):
    result = subprocess.run(
        [sys.executable, "-m", "pytest", str(project_path)],
        capture_output=True,
        text=True
    )

    return {
        "success": result.returncode == 0,
        "output": result.stdout + result.stderr,
        "return_code": result.returncode
    }
