import requests
import json

response = requests.post(
    "http://localhost:11434/api/chat",
    json={
        "model": "gpt-oss:20b",
        "messages": [
            {
                "role": "system",
                "content": """
You are a learning intent classifier.

Return only a JSON object containing:
- intent: explain, practice, or review
- topic: the subject the user wants to learn
- difficulty: beginner, intermediate, or advanced

Do not include markdown or additional text.
"""
            },
            {
                "role": "user",
                "content": "Give me a beginner exercise on attention mechanisms."
            }
        ],
        "stream": False
    },
    timeout=180
)

response.raise_for_status()

raw_output = response.json()["message"]["content"]

print("Raw output:", raw_output)
print("Type:", type(raw_output))

result = json.loads(raw_output)

print("Parsed type:", type(result))
print("Intent:", result["intent"])
print("Topic:", result["topic"])
print("Difficulty:", result["difficulty"])