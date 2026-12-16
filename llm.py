import requests

OLLAMA_URL = "http://localhost:11434/api/chat"

def chat(model, message, temperature = 0.7, json_mode = False, max_tokens = 400):
    payload = {
        "model": model,
        "messages": message,
        "stream": False,
        "options": {
            "temperature": temperature,
            "num_predict": max_tokens
        }
    }
    if json_mode:
        payload["format"] = "json"

    r = requests.post(OLLAMA_URL, json=payload, timeout=300)
    r.raise_for_status()
    return r.json()["message"]["content"]


def chat(model, messages, temperature=0.7, json_mode=False, max_tokens=400, seed=None):
    options = {"temperature": temperature, "num_predict": max_tokens}
    if seed is not None:
        options["seed"] = seed
    payload = {"model": model, "messages": messages, "stream": False, "options": options}
    if json_mode:
        payload["format"] = "json"
    r = requests.post(OLLAMA_URL, json=payload, timeout=300)
    r.raise_for_status()
    return r.json()["message"]["content"]