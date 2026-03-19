import requests
import os

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "llama-3.3-70b-versatile"

def ask_groq(prompt: str) -> str:
    headers = {
        "Authorization": f"Bearer {os.getenv('GROQ_API_KEY')}",
        "Content-Type": "application/json"
    }
    body = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": "Tu ek expert Indian farming advisor hai. Hindi mein practical jawab de."},
            {"role": "user",   "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 512
    }
    r = requests.post(GROQ_URL, headers=headers, json=body, timeout=30)
    if r.status_code == 200:
        return r.json()["choices"][0]["message"]["content"]
    return f"Error: {r.text}"


def get_weather_data(city: str) -> dict | None:
    url = (
        f"http://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={os.getenv('WEATHER_API_KEY')}&units=metric&lang=en"
    )
    try:
        r = requests.get(url, timeout=10)
        return r.json() if r.status_code == 200 else None
    except Exception:
        return None


def get_weather_advice(city: str) -> dict:
    weather = get_weather_data(city)
    if not weather:
        return {"error": "Shehar nahi mila"}

    advice_prompt = f"""
City: {city}
Temperature: {weather['main']['temp']}°C
Humidity: {weather['main']['humidity']}%
Weather: {weather['weather'][0]['description']}
Wind: {weather['wind']['speed']} m/s

Is mausam mein farmer ko kya karna chahiye?
- Sinchai karni chahiye ya nahi?
- Koi spray karna chahiye?
- Fasal ko koi khatara hai?
- Kal ke liye kya tayyari?

Short, practical Hindi mein jawab do.
"""
    return {
        "city":        city,
        "temp":        weather["main"]["temp"],
        "humidity":    weather["main"]["humidity"],
        "wind":        weather["wind"]["speed"],
        "condition":   weather["weather"][0]["description"],
        "ai_advice":   ask_groq(advice_prompt)
    }
