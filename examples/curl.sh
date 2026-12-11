#!/usr/bin/env bash
# Try several free AI APIs from the terminal. Each block runs only if its key is set.
#   bash examples/curl.sh
set -u

ask() { # name base_url key model
  echo "== $1 ($4)"
  curl -sS "$2/chat/completions" \
    -H "Content-Type: application/json" \
    ${3:+-H "Authorization: Bearer $3"} \
    -d "{\"model\": \"$4\", \"messages\": [{\"role\": \"user\", \"content\": \"Say hi in five words\"}]}" \
    | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["choices"][0]["message"]["content"] if "choices" in d else d)'
  echo
}

# No key needed
ask "BlockRun" "https://blockrun.ai/api/v1" "" "nvidia/nemotron-3.5-lightning"

[ -n "${GROQ_API_KEY:-}" ]       && ask "Groq" "https://api.groq.com/openai/v1" "$GROQ_API_KEY" "openai/gpt-oss-120b"
[ -n "${GEMINI_API_KEY:-}" ]     && ask "Google AI Studio" "https://generativelanguage.googleapis.com/v1beta/openai" "$GEMINI_API_KEY" "gemini-3.8-flash"
[ -n "${OPENROUTER_API_KEY:-}" ] && ask "OpenRouter" "https://openrouter.ai/api/v1" "$OPENROUTER_API_KEY" "google/gemma-4-31b-it:free"
[ -n "${NVIDIA_API_KEY:-}" ]     && ask "NVIDIA NIM" "https://integrate.api.nvidia.com/v1" "$NVIDIA_API_KEY" "z-ai/glm-5.3-flash"
[ -n "${ZAI_API_KEY:-}" ]        && ask "Z.AI" "https://api.z.ai/api/paas/v4" "$ZAI_API_KEY" "glm-4.7-flash"
exit 0
