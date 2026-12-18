import requests

payload = {
    "model": "gpt-oss:20b",
    "messages": [
        {
            "role": "user",
            "content": "Explain what an AI agent harness is in two sentences."
        }
    ],
    "stream": False,
}

response = requests.post(
    "http://localhost:11434/api/chat",
    json=payload,
    timeout=180,
)

response.raise_for_status()

result = response.json()

print(result["message"]["content"])