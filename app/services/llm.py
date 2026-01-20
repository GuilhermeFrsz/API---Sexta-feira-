import requests
import json
from app.core.config import OLLAMA_HOST, DEFAULT_MODEL

def stream_response(prompt: str):
    url = f"{OLLAMA_HOST}/api/generate"

    payload = {
        "model": DEFAULT_MODEL,
        "prompt": prompt,
        "stream": True
    }

    with requests.post(url, json=payload, stream=True) as response:
        for line in response.iter_lines():
            if line:
                data = json.loads(line.decode("utf-8"))
                yield data.get("response", "")
