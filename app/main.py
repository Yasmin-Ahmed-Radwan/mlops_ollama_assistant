import gradio as gr
import requests
from fastapi import FastAPI

LOCAL_OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5-coder:1.5b"


def generate_text(prompt: str, model_name: str) -> str:
    prompt = prompt.strip()
    if not prompt:
        return "Please enter a prompt."

    payload = {
        "model": model_name,
        "prompt": prompt,
        "system": (
            "You are a coding assistant. When asked to write a function, "
            "return a complete function in the requested language."
        ),
        "stream": False,
        "options": {"temperature": 0.1, "num_predict": 512},
    }

    try:
        response = requests.post(
            LOCAL_OLLAMA_ENDPOINT, json=payload, timeout=180
        )
        response.raise_for_status()
    except requests.ConnectionError:
        return "Could not connect to Ollama. Open the Ollama app and try again."
    except requests.Timeout:
        return "Ollama timed out. Try a shorter prompt."
    except requests.HTTPError as error:
        if response.status_code == 404:
            return f"Model missing. Run: ollama pull {model_name}"
        return f"Ollama returned an error: {error}"

    return response.json().get("response", "").strip() or "No response found."


model_dropdown = gr.Dropdown(
    choices=[MODEL_NAME],
    value=MODEL_NAME,
    label="Select Model (Local)",
)

gui = gr.Interface(
    fn=generate_text,
    inputs=[
        gr.Textbox(
            lines=3,
            label="Your Prompt",
            placeholder="Describe the function you want to generate...",
        ),
        model_dropdown,
    ],
    outputs=gr.Textbox(lines=12, label="Generated Text"),
    title="Ollama Local Coding Assistant",
    description="Generate functions with a coding model running locally in Ollama.",
)

app = FastAPI(title="Ollama Local Coding API")
app = gr.mount_gradio_app(app, gui, path="/")
