import sys
import subprocess
import time
import json

from voice import record_audio
from brain import ask_jarvis
from executor import create_file, list_files, run_python_script


def start_ollama_server():
    return subprocess.Popen(["ollama", "serve"])


def main():
    print("[Jarvis] Starting Ollama server...")
    ollama_process = start_ollama_server()

    time.sleep(3)

    print("[Jarvis] Voice + AI system started.")
    print("Speak your command. Ctrl+C to exit.\n")

    while True:
        text = record_audio()
        text = text.lower().strip()

        print("[You]:", text)

        response = ask_jarvis(text)

        try:
            data = json.loads(response)

            if data["action"] == "chat":
                print("[Jarvis]:", data["message"])

            elif data["action"] == "create_file":
                result = create_file(
                    data["filename"],
                    data.get("content", "")
                )
                print("[Jarvis]:", result)

            elif data["action"] == "list_files":
                result = list_files()
                print("[Jarvis]:", result)

            elif data["action"] == "run_python_script":
                result = run_python_script(data["filename"])
                print("[Jarvis]:", result)

            else:
                print("[Jarvis]: Unknown action.")

        except Exception:
            print("[Jarvis]:", response)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[Jarvis] Shutting down.")
        subprocess.run(["pkill", "-f", "ollama"])
        sys.exit(0)
