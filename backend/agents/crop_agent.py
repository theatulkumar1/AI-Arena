import requests
import os

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "llama-3.3-70b-versatile"

def ask_groq(prompt: str, system: str = "Tu ek expert Indian farming advisor hai. Hindi aur English mix mein simple aur practical jawab de.") -> str:
    headers = {
        "Authorization": f"Bearer {os.getenv('GROQ_API_KEY')}",
        "Content-Type": "application/json"
    }
    body = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": "Tu ek expert Indian farming advisor hai. Hindi aur English mix mein simple aur practical jawab de."},
            {"role": "user",   "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 1024
    }
    r = requests.post(GROQ_URL, headers=headers, json=body, timeout=30)
    if r.status_code == 200:
        return r.json()["choices"][0]["message"]["content"]
    return f"Error {r.status_code}: {r.text}"


def get_crop_advice(crop: str, soil: str, location: str, question: str, system: str = "Tu ek expert Indian farming advisor hai. Hindi mein jawab de.") -> str:
    prompt = f"""
Farmer ki details:
- Fasal: {crop or 'pata nahi'}
- Mitti: {soil}
- Location: {location or 'India'}
- Sawaal: {question}

Jawab mein include karo:
1. Seedha aur simple advice
2. Practical steps (kya karna chahiye abhi)
3. Warning (agar koi problem ho)
4. Aaj ka action plan

Short aur farmer-friendly jawab do.
"""
    return ask_groq(prompt, system)


def get_daily_plan(state: str, system: str = "Tu ek expert Indian farming advisor hai. Hindi mein jawab de.") -> str:
    prompt = f"""
Ek {state} ke kisan ke liye aaj ka complete farming action plan banao.

Format:
- Subah (6-9 AM): kya karna hai
- Dopahar (10 AM - 1 PM): kya karna hai
- Shaam (4-7 PM): kya karna hai
- Raat (7-9 PM): kal ke liye planning

Short, practical. Har slot mein 2-3 kaam.
"""
    return ask_groq(prompt, system)
