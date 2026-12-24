# The message our bot will send to an AI model. Lesson 35 sends it for real.
import json

question = "Are you around on Saturday afternoon?"
messages = [
    {"role": "user", "content": [{"text": question}]},
]
print(json.dumps(messages, indent=2))
