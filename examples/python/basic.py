#!/usr/bin/env python3
"""The smallest possible free AI API call.

    pip install openai
    export GROQ_API_KEY=...          # free at https://console.groq.com/keys
    python examples/python/basic.py

Change BASE_URL, KEY_ENV and MODEL to use any provider in providers/README.md.
"""
import os

from openai import OpenAI

BASE_URL = "https://api.groq.com/openai/v1"
KEY_ENV = "GROQ_API_KEY"
MODEL = "openai/gpt-oss-120b"

client = OpenAI(base_url=BASE_URL, api_key=os.environ[KEY_ENV])
reply = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are concise."},
        {"role": "user", "content": "Give me 3 ideas for a weekend project using a free LLM API."},
    ],
)
print(reply.choices[0].message.content)
print(f"\nTokens used: {reply.usage.total_tokens if reply.usage else 'n/a'}")
