# ✅ ollama_test.py — Updated for Ollama v0.1.0+
import requests
import json

url = "http://localhost:11434/api/chat"  # ← CHANGED: use /api/chat
payload = {
    "model": "llama3.2:latest",
    "messages": [
        {"role": "user", "content": "Hello, what is your name?"}
    ],
    "stream": False
}

try:
    print("📡 Connecting to Ollama...")
    response = requests.post(url, json=payload, timeout=30)
    response.raise_for_status()  # Will raise error for 4xx/5xx

    result = response.json()
    reply = result.get("message", {}).get("content", "No response received").strip()

    print("✅ SUCCESS!")
    print("🤖 MODEL SAYS:\n" + "="*50)
    print(reply)
    print("="*50)

except requests.exceptions.ConnectionError:
    print("❌ ERROR: Cannot connect to Ollama. Is 'ollama serve' running?")
except requests.exceptions.Timeout:
    print("❌ ERROR: Request timed out.")
except requests.exceptions.HTTPError as e:
    print(f"❌ HTTP ERROR: {e}")
    print("Response body:", response.text)
except Exception as e:
    print(f"❌ GENERAL ERROR: {e}")