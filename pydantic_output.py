import requests
import json

from typing import Literal
from pydantic import BaseModel, ConfigDict, ValidationError


class LearningIntent(BaseModel):

    model_config = ConfigDict(
        strict=True,
        extra="forbid"
    )

    intent: Literal["explain", "practice", "review"]
    topic: str
    difficulty: Literal[
        "beginner", "intermediate", "advanced"
    ]


intent_schema = LearningIntent.model_json_schema()

response = requests.post(
    "http://localhost:11434/api/chat",
    json={
        "model": "gpt-oss:20b",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a learning intent classifier. "
                    "Follow this schema: "
                    + json.dumps(intent_schema)
                )
            },
            {
                "role": "user",
                "content": "Give me a beginner exercise on attention."
            }
        ],
        "format": intent_schema,
        "stream": False
    },
    timeout=180
)

response.raise_for_status()

raw_output = response.json()["message"]["content"]

try:
    result = LearningIntent.model_validate_json(raw_output)

    print("Intent:", result.intent)
    print("Topic:", result.topic)
    print("Difficulty:", result.difficulty)

except ValidationError as error:
    print("Invalid model response:", error)