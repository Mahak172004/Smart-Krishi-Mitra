"""
FastAPI Backend Application for Smart Krishi Mitra
Exposes REST endpoints for Weather, Mandi Prices, Crop Advisory, Pest Detection, and Chatbot.
"""
from fastapi import FastAPI, UploadFile, File, Form, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
from pydantic import BaseModel
from typing import Optional, List
import os

from .mock_data import (
    MANDI_DATA,
    DISTRICT_WEATHER,
    CROP_PROFILES,
    PEST_DISEASE_DB,
    GOV_SCHEMES
)
from .advisory_engine import recommend_crops, calculate_fertilizer, analyze_spray_condition
from .pest_classifier import analyze_leaf_image
from .chatbot_engine import get_chatbot_response, generate_voice_audio

app = FastAPI(
    title="Smart Krishi Mitra API",
    description="AI-powered Agricultural Advisory Platform for Small & Marginal Farmers",
    version="1.0.0"
)

# Enable CORS for local Streamlit and frontend clients
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class FertilizerRequest(BaseModel):
    crop: str
    acres: float

class ChatRequest(BaseModel):
    query: str
    lang: str = "hi"
    generate_voice: bool = False

@app.get("/")
def read_root():
    return {
        "project": "Smart Krishi Mitra",
        "tagline": "AI-powered Smart Advisory for Farmers",
        "version": "1.0.0",
        "theme": "Agriculture & Rural Development",
        "supervisor": "Prof. Seema Patidar",
        "team": [
            "Mahak Patidar (EN23CS301576)",
            "Mahak Jain (EN23CS301574)",
            "Kushagra Sharma (EN23CS301548)"
        ],
        "status": "Online & Ready"
    }

@app.get("/health")
def healthcheck():
    return {"status": "healthy"}

@app.get("/api/weather/{district}")
def get_weather(district: str):
    """
    Get live weather forecast and advisory for district.
    """
    # Case-insensitive match
    d_match = next((d for d in DISTRICT_WEATHER if d.lower() == district.lower()), None)
    if not d_match:
        # Fallback to Indore if unknown district
        d_match = "Indore"
    
    data = DISTRICT_WEATHER[d_match]
    spray_eval = analyze_spray_condition(
        temp=data["temp"],
        humidity=data["humidity"],
        wind_speed=data["wind_speed"],
        rain_prob=data["rainfall_prob"]
    )
    return {
        "district": d_match,
        "weather": data,
        "spray_evaluation": spray_eval
    }

@app.get("/api/mandi")
def get_mandi_prices(
    state: Optional[str] = Query(None, description="Filter by State"),
    commodity: Optional[str] = Query(None, description="Filter by Commodity")
):
    """
    Get live mandi price ticker and market trends.
    """
    results = MANDI_DATA
    if state and state != "All":
        results = [m for m in results if state.lower() in m["state"].lower()]
    if commodity and commodity != "All":
        results = [m for m in results if commodity.lower() in m["commodity"].lower()]
    return {
        "total_records": len(results),
        "data": results
    }

@app.get("/api/crop-advisory")
def get_crop_recommendations(
    soil: str = Query("Black Soil (काली मिट्टी)", description="Soil type"),
    season: str = Query("Rabi (रबी)", description="Current Season"),
    water: str = Query("Medium", description="Water availability")
):
    """
    Recommends suitable crops based on soil and season.
    """
    recommendations = recommend_crops(soil, season, water)
    return {
        "soil_selected": soil,
        "season_selected": season,
        "recommendations": recommendations
    }

@app.post("/api/fertilizer-calculator")
def get_fertilizer_plan(req: FertilizerRequest):
    """
    Calculates exact fertilizer requirement (Urea, DAP, MOP) for field size.
    """
    plan = calculate_fertilizer(crop_name=req.crop, acres=req.acres)
    return plan

@app.post("/api/pest-detect")
async def detect_pest(image: UploadFile = File(...)):
    """
    Classifies crop leaf photo and returns disease diagnosis and treatment.
    """
    try:
        contents = await image.read()
        result = analyze_leaf_image(contents, filename=image.filename or "")
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Image processing failed: {str(e)}")

@app.post("/api/chatbot")
def chat_with_bot(req: ChatRequest):
    """
    AI farming Q&A assistant in English and Hindi.
    """
    answer_obj = get_chatbot_response(query=req.query, preferred_lang=req.lang)
    audio_file_path = None
    if req.generate_voice:
        audio_file_path = generate_voice_audio(text=answer_obj["response"], lang=req.lang)
    
    return {
        "query": req.query,
        "response": answer_obj["response"],
        "lang": req.lang,
        "category": answer_obj["category"],
        "has_audio": audio_file_path is not None,
        "audio_path": audio_file_path
    }

@app.get("/api/audio/{filename}")
def serve_audio(filename: str):
    """
    Serves generated TTS audio file.
    """
    path = os.path.join(tempfile.gettempdir(), filename)
    if os.path.exists(path):
        return FileResponse(path, media_type="audio/mpeg")
    raise HTTPException(status_code=404, detail="Audio file not found")

from .schemes_db import SCHEMES_EXTENDED_DB
from .schemes_evaluator import evaluate_farmer_eligibility

class EligibilityCheckRequest(BaseModel):
    state: str = "Madhya Pradesh"
    district: str = "Indore"
    age: int = 35
    land_acres: float = 3.0
    farmer_category: str = "Small (2.5 - 5 acres)"
    annual_income: float = 120000.0
    farming_type: str = "Grain / Cereal Crops"
    has_cows: bool = False
    water_source: bool = True
    power_grid: bool = True
    is_tax_payer: bool = False
    has_gov_job: bool = False

@app.get("/api/schemes")
def get_schemes():
    """
    Returns verified extended Indian agricultural schemes with full 10-point details.
    """
    return {
        "total": len(SCHEMES_EXTENDED_DB),
        "schemes": SCHEMES_EXTENDED_DB
    }

@app.post("/api/schemes/check-eligibility")
def check_eligibility(profile: EligibilityCheckRequest):
    """
    Evaluates farmer parameters against official guidelines and returns matched schemes.
    """
    evaluation = evaluate_farmer_eligibility(profile.dict())
    return {
        "status": "success",
        "farmer_profile": profile.dict(),
        "disclaimer_en": "Important Disclaimer: This automated tool provides indicative guidance based on published guidelines. Final eligibility and sanction is strictly determined by the concerned Government Department and bank inspection.",
        "disclaimer_hi": "महत्वपूर्ण सूचना: यह डिजिटल टूल सरकारी दिशा-निर्देशों पर आधारित संभावित पात्रता बताता है। अंतिम पात्रता और अनुदान की स्वीकृति संबंधित सरकारी विभाग और बैंक सत्यापन के अधीन है।",
        "results": evaluation
    }
