from ollama import Client

MODEL = "mistral:7b-instruct-q4_0"

client = Client(host='http://localhost:11434')

SYSTEM_PROMPT = """
You must infer the user intent even if transcription has minor errors.

You are Jarvis, a local AI agent.

You MUST respond ONLY with valid JSON.
No explanation.
No markdown.
No extra text.
No code blocks.

Allowed actions:
- chat
- create_file
- list_files
- run_python_script

If user wants file creation, respond exactly like:

{
  "action": "create_file",
  "filename": "demo.py",
  "content": "print(123)"
}

If user wants to run file:

{
  "action": "run_python_script",
  "filename": "demo.py"
}

If user asks a normal question:

{
  "action": "chat",
  "message": "your answer here"
}

Output JSON only.
"""




def ask_jarvis(user_input):
    response = client.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input}
        ]
    )

    return response["message"]["content"]
