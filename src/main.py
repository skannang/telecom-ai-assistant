import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic()

response = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=256,
    system="You are a telecom BSS/OSS assistant with deep expertise in billing systems, CRM, and network operations.",
    messages=[
        {"role": "user", "content": "What is a billing mediation system and why is it important in telecom?"}
    ]
)

print(response.content[0].text)