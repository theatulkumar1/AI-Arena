import requests
import base64
import os

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

def detect_disease(image_bytes: bytes, filename: str = "leaf.jpg") -> str:
    ext  = filename.split(".")[-1].lower()
    mime = "image/png" if ext == "png" else "image/jpeg"
    img_b64 = base64.b64encode(image_bytes).decode()

    headers = {
        "Authorization": f"Bearer {os.getenv('GROQ_API_KEY')}",
        "Content-Type": "application/json"
    }
    body = {
        "model": "meta-llama/llama-4-scout-17b-16e-instruct",
        "messages": [{
            "role": "user",
            "content": [
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:{mime};base64,{img_b64}"}
                },
                {
                    "type": "text",
                    "text": (
                        "Tum ek plant disease expert ho. Is patte ki photo dekho aur farmer ko batao:\n"
                        "1. Bimari ka naam (agar hai, warna 'Healthy' likho)\n"
                        "2. Kya symptoms dikh rahe hain\n"
                        "3. Step by step ilaaj\n"
                        "4. Indian market mein available dawai\n"
                        "5. Kitne din mein theek hoga\n\n"
                        "Jawab Hindi aur English dono mein simple rakho."
                    )
                }
            ]
        }],
        "max_tokens": 1024
    }
    try:
        r = requests.post(GROQ_URL, headers=headers, json=body, timeout=30)
        if r.status_code == 200:
            return r.json()["choices"][0]["message"]["content"]
        return f"Vision Error {r.status_code}: {r.text}"
    except Exception as e:
        return f"Connection error: {str(e)}"
