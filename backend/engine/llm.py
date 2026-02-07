import requests
import json

# --- CONFIGURATION ---
# ⚠️ IMPORTANT: Before uploading to GitHub, remove your actual key!
# Use a placeholder like "gsk_..." or load it from an environment variable.
API_KEY = "PASTE_YOUR_GROQ_KEY_HERE" 

# The Model: Llama 3.3 (Smartest & Fastest)
MODEL = "llama-3.3-70b-versatile"

def generate_answer(question: str, context_chunks: list[str] = None) -> str:
    """
    Sends the user's question to Groq's Cloud API via the Phone.
    """
    url = "https://api.groq.com/openai/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    # System prompt: Defines the AI's personality
    system_prompt = (
        "You are a high-performance Edge AI running on a local cluster. "
        "Keep answers precise, technical, and concise. "
        "Use Markdown for formatting code and lists."
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question}
    ]

    payload = {
        "model": MODEL,
        "messages": messages,
        "temperature": 0.5,
        "max_tokens": 1024
    }

    try:
        response = requests.post(url, headers=headers, json=payload)
        
        if response.status_code != 200:
            return f"Error {response.status_code}: {response.text}"
            
        data = response.json()
        return data['choices'][0]['message']['content']

    except Exception as e:
        return f"Connection Error: {str(e)}"