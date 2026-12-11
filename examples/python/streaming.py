#!/usr/bin/env python3
"""Stream tokens as they arrive (works on every OpenAI-compatible provider).

    pip install openai
    export GEMINI_API_KEY=...        # free at https://aistudio.google.com/apikey
    python examples/python/streaming.py
"""
import os

from openai import OpenAI

client = OpenAI(base_url="https://generativelanguage.googleapis.com/v1beta/openai", api_key=os.environ["GEMINI_API_KEY"])
stream = client.chat.completions.create(
    model="gemini-3.8-flash",
    messages=[{"role": "user", "content": "Tell a 100-word story about a developer who never paid for an API."}],
    stream=True,
)
for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
