import os
import subprocess

WORKSPACE_DIR = os.path.join(os.getcwd(), "workspace")


def safe_path(path):
    full_path = os.path.abspath(path)
    return full_path.startswith(WORKSPACE_DIR)


def create_file(filename, content=""):
    path = os.path.join(WORKSPACE_DIR, filename)

    if not safe_path(path):
        return "Access denied."

    with open(path, "w") as f:
        f.write(content)

    return f"File {filename} created."


def list_files():
    return os.listdir(WORKSPACE_DIR)


def run_python_script(filename):
    path = os.path.join(WORKSPACE_DIR, filename)

    if not safe_path(path):
        return "Access denied."

    try:
        result = subprocess.run(
            ["python", path],
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.stdout or result.stderr
    except subprocess.TimeoutExpired:
        return "Execution timed out."
