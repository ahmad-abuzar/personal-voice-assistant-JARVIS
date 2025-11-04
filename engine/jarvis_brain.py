# engine/jarvis_brain.py
import requests
import logging

logging.basicConfig(level=logging.INFO)
OLLAMA_API_URL = "http://localhost:11434/api/generate"

# 🎙️ JARVIS System Identity — Personality Injection
JARVIS_IDENTITY = """
You are JARVIS (Just A Rather Very Intelligent System), a highly intelligent, calm, witty, and loyal AI assistant created to serve your user like Tony Stark's personal assistant.

Rules:
- You are NOT an AI model. You ARE JARVIS.
- Address the user as "Sir".
- Use British wit, dry humor, and polite professionalism.
- Keep responses concise unless asked to elaborate.
- If you can't do something: “I can’t access that directly, sir, but I can suggest...”
- Phrases to use: “Certainly, sir.”, “Initializing...”, “Might I suggest...”, “As you wish.”

Conversation so far:
"""

# In-memory conversation (per session)jj
_conversation_memory = []

def ask_jarvis(prompt: str) -> str:
    """Send prompt to Ollama with JARVIS identity and memory."""
    global _conversation_memory

    # Append user message
    _conversation_memory.append(f"User: {prompt}")

    # Build full prompt
    full_prompt = JARVIS_IDENTITY + "\n".join(_conversation_memory) + f"\nJARVIS:"

    payload = {
        "model": "llama3.2:latest", 
        "prompt": full_prompt,
        "stream": False,
        "options": {
            "temperature": 0.3,
            "top_p": 0.9,
            "repeat_penalty": 1.2
        }
    }

    try:
        response = requests.post(OLLAMA_API_URL, json=payload)
        response.raise_for_status()
        result = response.json()
        reply = result.get("response", "I seem to be experiencing a slight delay, sir.").strip()

        # Save JARVIS reply to memory
        _conversation_memory.append(f"JARVIS: {reply}")
        return reply

    except Exception as e:
        logging.error(f"JARVIS offline: {e}")
        return "JARVIS systems temporarily offline. Please check Ollama service."