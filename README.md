# Local AI Assistant - MLOps Lab

A FastAPI and Gradio application that uses the qwen2.5-coder:1.5b
model through a local Ollama server to generate functions.

## Run on Windows

Install and open Ollama, then run these commands in PowerShell
from the project folder:

```powershell
ollama pull qwen2.5-coder:1.5b
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open <http://127.0.0.1:8000>.


![Example run, part 1](<./Screenshot (1).png>)

![Example run, part 2](<./Screenshot (2).png>)
