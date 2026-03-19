from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import uvicorn

load_dotenv()

from agents.crop_agent    import get_crop_advice, get_daily_plan
from agents.disease_agent import detect_disease
from agents.weather_agent import get_weather_advice
from agents.market_agent  import get_market_advice

app = FastAPI(title="CropWise AI API", version="1.0")

# Allow Streamlit frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Health check ──────────────────────────────────────────────────────────────
@app.get("/")
def root():
    return {"status": "CropWise AI backend chal raha hai!"}


# ── Crop Advisor ──────────────────────────────────────────────────────────────
@app.post("/crop/advice")
def crop_advice(
    crop:     str = Form(""),
    soil:     str = Form("Loamy"),
    location: str = Form("India"),
    question: str = Form(...),
    lang:     str = Form("Tu ek expert Indian farming advisor hai. Hindi mein jawab de.")
):
    result = get_crop_advice(crop, soil, location, question, lang)
    return {"advice": result}


# ── Daily Plan ────────────────────────────────────────────────────────────────
@app.post("/crop/plan")
def daily_plan(
    state: str = Form("Uttar Pradesh"),
    lang:  str = Form("Tu ek expert Indian farming advisor hai. Hindi mein jawab de.")
):
    result = get_daily_plan(state, lang)
    return {"plan": result}


# ── Disease Detection ─────────────────────────────────────────────────────────
@app.post("/disease/detect")
async def disease_detect(file: UploadFile = File(...)):
    image_bytes = await file.read()
    result = detect_disease(image_bytes, file.filename)
    return {"result": result}


# ── Weather Agent ─────────────────────────────────────────────────────────────
@app.get("/weather/{city}")
def weather(city: str):
    result = get_weather_advice(city)
    return result


# ── Market Agent ──────────────────────────────────────────────────────────────
@app.get("/market/{commodity}/{state}")
def market(commodity: str, state: str):
    result = get_market_advice(commodity, state)
    return result


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
