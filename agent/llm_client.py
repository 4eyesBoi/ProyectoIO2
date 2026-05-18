import requests


OLLAMA_URL = "http://localhost:11434/api/generate"


def consultar_modelo(prompt):

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "qwen2.5:7b",
            "prompt": prompt,
            "stream": False
        }
    )

    data = response.json()

    return data["response"]