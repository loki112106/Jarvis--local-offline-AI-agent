ReadMe
Jarvis – Secure Local Voice AI Agent

 Overview
Jarvis is a secure, locally-executed voice-controlled AI agent built using:
- Whisper (Speech-to-Text)
- Ollama (Mistral 7B Q4)
- Structured JSON tool execution
- Workspace-restricted automation layer

 Features
- Voice-based interaction
- Local LLM reasoning
- Controlled file creation and execution
- Secure subprocess management
- Automatic Ollama startup & shutdown

 Security Design
- No background daemons
- No unrestricted shell access
- Workspace-only file operations
- Manual runtime execution
- Controlled shutdown on exit

 Run
1. Activate virtual environment
2. Install dependencies
3. Run:
   python main.py

Tech Stack
Python, Whisper, Ollama, macOS automation
