import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen3:8b"


def generate_command(request: str) -> str:

    prompt = f"""
You are a Linux and DevOps command assistant.

Convert the user's request into ONE shell command.

User request:
{request}

Return ONLY the command.
Do not explain it.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["response"].strip()

