"""
Advisory Engine for Smart Krishi Mitra
Handles:
- Soil & Season Crop Recommendations
- Precision Fertilizer Calculation (Urea, DAP, MOP, Organic Alternatives)
- Weather Impact & Spray Feasibility Logic
"""
from typing import Dict, Any, List
from .mock_data import CROP_PROFILES

SOIL_TYPES = [
    "Black Soil (काली मिट्टी)",
    "Alluvial Soil (जलोढ़ मिट्टी)",
    "Red & Yellow Soil (लाल-पीली मिट्टी)",
    "Sandy Loam (बलुई दोमट)",
    "Clay Loam (दोमट मिट्टी)"
]

SEASONS = [
    "Rabi (रबी - Winter)",
    "Kharif (खरीफ - Monsoon)",
    "Zaid (जायद - Summer)"
]

def recommend_crops(soil: str, season: str, water_availability: str = "Medium") -> List[Dict[str, Any]]:
    """
    Returns list of recommended crops matching soil and season criteria.
    """
    recommended = []
    clean_season = season.split()[0]  # Rabi, Kharif, Zaid
    
    for crop_name, details in CROP_PROFILES.items():
        is_season_match = clean_season in details["season"] or "वर्षभर" in details["season"]
        soil_match_score = 0
        for s in details["suitable_soils"]:
            if soil.split()[0].lower() in s.lower():
                soil_match_score += 1
        
        if is_season_match:
            suitability = "Highly Suitable" if soil_match_score > 0 else "Moderately Suitable"
            recommended.append({
                "crop": crop_name,
                "suitability": suitability,
                "duration": details["duration_days"],
                "sowing_time": details["sowing_time"],
                "water_req": details["water_requirement"],
                "expected_yield": details["expected_yield"],
                "varieties": details["best_varieties"],
                "guidance_en": details["guidance_en"],
                "guidance_hi": details["guidance_hi"]
            })
            
    # Sort highly suitable first
    recommended.sort(key=lambda x: 0 if x["suitability"] == "Highly Suitable" else 1)
    return recommended


def calculate_fertilizer(crop_name: str, acres: float) -> Dict[str, Any]:
    """
    Calculates precise Urea, DAP, and MOP in bags (50kg / 45kg) and kgs,
    along with organic amendments and application schedule.
    """
    crop_info = CROP_PROFILES.get(crop_name)
    if not crop_info:
        # Default fallback (Wheat general values)
        crop_info = CROP_PROFILES["Wheat (गेहूं)"]

    # Base rates per acre
    if "Wheat" in crop_name:
        urea_kg = 65 * acres
        dap_kg = 50 * acres
        mop_kg = 25 * acres
        zinc_kg = 5 * acres
    elif "Soybean" in crop_name:
        urea_kg = 20 * acres
        dap_kg = 40 * acres
        mop_kg = 20 * acres
        zinc_kg = 4 * acres
    elif "Gram" in crop_name:
        urea_kg = 15 * acres
        dap_kg = 40 * acres
        mop_kg = 15 * acres
        zinc_kg = 3 * acres
    elif "Mustard" in crop_name:
        urea_kg = 50 * acres
        dap_kg = 35 * acres
        mop_kg = 20 * acres
        zinc_kg = 10 * acres  # Bentonite Sulphur
    elif "Cotton" in crop_name:
        urea_kg = 75 * acres
        dap_kg = 50 * acres
        mop_kg = 35 * acres
        zinc_kg = 5 * acres
    else:
        urea_kg = 50 * acres
        dap_kg = 60 * acres
        mop_kg = 40 * acres
        zinc_kg = 5 * acres

    urea_bags_45 = round(urea_kg / 45, 1)
    dap_bags_50 = round(dap_kg / 50, 1)
    mop_bags_50 = round(mop_kg / 50, 1)

    # Organic requirements
    vermicompost_qtl = round(acres * 5.0, 1)
    neem_cake_kg = round(acres * 40.0, 1)

    return {
        "crop": crop_name,
        "acres": acres,
        "urea": {
            "total_kg": round(urea_kg, 1),
            "bags_45kg": urea_bags_45,
            "application": "Split: 33% at sowing, 33% at 1st irrigation (21 days), 33% at flowering/tillering",
            "application_hi": "विभाजन: 33% बुवाई पर, 33% पहली सिंचाई (21 दिन) पर, 33% कल्ले निकलते समय"
        },
        "dap": {
            "total_kg": round(dap_kg, 1),
            "bags_50kg": dap_bags_50,
            "application": "Full quantity as basal dose during final plowing or seed drill placement",
            "application_hi": "संपूर्ण मात्रा बुवाई के समय बेसल डोज के रूप में बीज के नीचे दें"
        },
        "mop": {
            "total_kg": round(mop_kg, 1),
            "bags_50kg": mop_bags_50,
            "application": "Full quantity at sowing to boost root vigor and disease resistance",
            "application_hi": "बुवाई के समय पूरा पोटाश डालें ताकि जड़ों का विकास व रोग प्रतिरोधक क्षमता बढ़े"
        },
        "micronutrients": {
            "name": "Zinc Sulphate 33% / Sulphur" if "Mustard" not in crop_name else "Bentonite Sulphur 90%",
            "dosage_kg": round(zinc_kg, 1),
            "tip_en": "Do not mix Zinc directly with DAP; apply 15 days apart.",
            "tip_hi": "जिंक और डीएपी को कभी एक साथ मिलाकर न डालें, 15 दिन का अंतर रखें।"
        },
        "organic_plan": {
            "vermicompost_qtl": vermicompost_qtl,
            "neem_cake_kg": neem_cake_kg,
            "biofertilizer": "Rhizobium / Azotobacter + PSB culture @ 250g per 10kg seed",
            "biofertilizer_hi": "राइजोबियम/एजोटोबैक्टर + पीएसबी कल्चर (250 ग्राम प्रति 10 किग्रा बीज)"
        }
    }


def analyze_spray_condition(temp: float, humidity: int, wind_speed: float, rain_prob: int) -> Dict[str, Any]:
    """
    Evaluates weather suitability for chemical or bio-spray operations.
    """
    status = "Favorable (अनुकूल)"
    color = "green"
    reasons = []

    if rain_prob > 40:
        status = "Unfavorable (प्रतिकूल - बारिश की संभावना)"
        color = "red"
        reasons.append(f"High rain probability ({rain_prob}%). Spray wash-off risk.")
    elif wind_speed > 18:
        status = "Not Recommended (हवा तेज है)"
        color = "orange"
        reasons.append(f"High wind speed ({wind_speed} km/h). Severe drift hazard.")
    elif temp > 35:
        status = "Caution (अधिक तापमान)"
        color = "orange"
        reasons.append(f"High temperature ({temp}°C). Liquid evaporates rapidly; spray only in early morning or late evening.")
    elif humidity < 30:
        status = "Sub-optimal (कम नमी)"
        color = "orange"
        reasons.append("Very dry air may reduce droplet absorption.")
    else:
        reasons.append("Optimal wind speed (< 15 km/h) and moderate temperature.")

    return {
        "status": status,
        "color": color,
        "reasons": reasons,
        "best_time_en": "6:30 AM - 10:00 AM or 4:30 PM - 6:30 PM",
        "best_time_hi": "सुबह 6:30 से 10:00 बजे या शाम 4:30 से 6:30 बजे"
    }
