import requests
import os

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "llama-3.3-70b-versatile"

MOCK_PRICES = {
    "Wheat":   {"price": 2150, "min": 2000, "max": 2300, "market": "Lucknow Mandi"},
    "Rice":    {"price": 3200, "min": 3000, "max": 3400, "market": "Varanasi Mandi"},
    "Tomato":  {"price": 1800, "min": 1500, "max": 2100, "market": "Kanpur Mandi"},
    "Onion":   {"price": 2400, "min": 2200, "max": 2600, "market": "Agra Mandi"},
    "Potato":  {"price": 1200, "min": 1000, "max": 1400, "market": "Allahabad Mandi"},
    "Cotton":  {"price": 6500, "min": 6200, "max": 6800, "market": "Nagpur Mandi"},
    "Soybean": {"price": 4800, "min": 4600, "max": 5000, "market": "Indore Mandi"},
    "Maize":   {"price": 1900, "min": 1700, "max": 2100, "market": "Patna Mandi"},
}

def ask_groq(prompt: str) -> str:
    headers = {
        "Authorization": f"Bearer {os.getenv('GROQ_API_KEY')}",
        "Content-Type": "application/json"
    }
    body = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": "Tu ek expert Indian agri-market advisor hai. Hindi mein practical jawab de."},
            {"role": "user",   "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 512
    }
    r = requests.post(GROQ_URL, headers=headers, json=body, timeout=30)
    if r.status_code == 200:
        return r.json()["choices"][0]["message"]["content"]
    return f"Error: {r.text}"


def get_live_price(commodity: str, state: str) -> dict | None:
    try:
        url = (
            "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070"
            f"?api-key={os.getenv('MARKET_API_KEY')}&format=json"
            f"&filters[commodity]={commodity}&filters[state]={state}&limit=1"
        )
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            records = r.json().get("records", [])
            if records:
                rec = records[0]
                return {
                    "price":  rec.get("modal_price", "N/A"),
                    "min":    rec.get("min_price",   "N/A"),
                    "max":    rec.get("max_price",   "N/A"),
                    "market": rec.get("market",      "N/A"),
                    "live":   True
                }
        return None
    except Exception:
        return None


def get_market_advice(commodity: str, state: str) -> dict:
    live = get_live_price(commodity, state)
    data = live if live else {**MOCK_PRICES.get(commodity, {"price": 2000, "min": 1800, "max": 2200, "market": "Local Mandi"}), "live": False}

    prompt = f"""
Fasal: {commodity}
State: {state}
Modal Price: ₹{data['price']} per quintal
Min: ₹{data['min']}, Max: ₹{data['max']}
Mandi: {data.get('market')}

Farmer ko seedha batao:
1. Abhi bechna chahiye ya wait karna chahiye?
2. Kitne din mein price change hoga?
3. Zyada munafa kaise milega?

5-6 lines mein Hindi mein jawab do.
"""
    return {
        "commodity": commodity,
        "state":     state,
        "price":     data["price"],
        "min":       data["min"],
        "max":       data["max"],
        "market":    data.get("market"),
        "is_live":   data.get("live", False),
        "ai_advice": ask_groq(prompt)
    }
