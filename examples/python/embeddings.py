#!/usr/bin/env python3
"""Free embeddings + a tiny semantic search, no vector database needed.

    pip install openai
    export OVH_API_KEY=...   # optional: OVH AI Endpoints also works anonymously at 2 requests/minute
    python examples/python/embeddings.py

Other free embedding models: models/embeddings.md
"""
import math
import os

from openai import OpenAI

client = OpenAI(base_url="https://oai.endpoints.kepler.ai.cloud.ovh.net/v1", api_key=os.environ.get("OVH_API_KEY", "anonymous"))
MODEL = "bge-m3"

docs = [
    "Groq runs open models on LPU chips and is very fast.",
    "Ollama runs models locally on your own computer.",
    "OpenRouter gives one key for many models, some of them free.",
    "Cloudflare Workers AI includes 10,000 free neurons per day.",
]


def embed(texts):
    return [d.embedding for d in client.embeddings.create(model=MODEL, input=texts).data]


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))


doc_vecs = embed(docs)
query = "Which one keeps my data on my machine?"
q = embed([query])[0]
best = max(range(len(docs)), key=lambda i: cosine(q, doc_vecs[i]))
print(f"Q: {query}\nA: {docs[best]}")
