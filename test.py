import requests

payload = {
    "model": "qwen2.5-coder:1.5b",
    "prompt": "Write a Python function named is_even(n). Return only the function.",
    "stream": False,
    "options": {"temperature": 0.1, "num_predict": 128},
}

response = requests.post(
    "http://localhost:11434/api/generate", json=payload, timeout=180
)
response.raise_for_status()
result = response.json()

generated_text = result.get("response", "").strip()
if not result.get("done") or not generated_text:
    raise RuntimeError("Ollama did not return a completed response.")

print("Model:", result.get("model"))
print("Finished:", result.get("done"))
print("Generated text:")
print(generated_text)
