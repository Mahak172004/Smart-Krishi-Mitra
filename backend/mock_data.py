"""
Smart Krishi Mitra - Mock and Reference Agricultural Data
Contains comprehensive, realistic data for Indian agriculture:
- Mandi prices across states & commodities
- Weather information and advisories
- Crop and soil profiles
- Pest & disease treatment catalog
- Government agricultural schemes & FAQs
"""

MANDI_DATA = [
    {
        "id": "MP-IND-01",
        "state": "Madhya Pradesh",
        "district": "Indore",
        "market": "Indore (F&V)",
        "commodity": "Soybean",
        "variety": "Yellow JS-9560",
        "arrival_date": "2026-10-28",
        "min_price": 4550,
        "max_price": 5020,
        "modal_price": 4820,
        "unit": "Rs/Quintal",
        "msp": 4892,
        "trend": "up",
        "change_pct": 2.1
    },
    {
        "id": "MP-IND-02",
        "state": "Madhya Pradesh",
        "district": "Indore",
        "market": "Indore Mandi",
        "commodity": "Wheat (गेहूं)",
        "variety": "Sharbati / Lokwan",
        "arrival_date": "2026-10-28",
        "min_price": 2720,
        "max_price": 3150,
        "modal_price": 2940,
        "unit": "Rs/Quintal",
        "msp": 2425,
        "trend": "up",
        "change_pct": 1.4
    },
    {
        "id": "MP-IND-03",
        "state": "Madhya Pradesh",
        "district": "Indore",
        "market": "Choithram Mandi",
        "commodity": "Onion (प्याज)",
        "variety": "Nasik Red",
        "arrival_date": "2026-10-28",
        "min_price": 1800,
        "max_price": 2450,
        "modal_price": 2150,
        "unit": "Rs/Quintal",
        "msp": None,
        "trend": "down",
        "change_pct": -3.5
    },
    {
        "id": "MP-UJJ-01",
        "state": "Madhya Pradesh",
        "district": "Ujjain",
        "market": "Ujjain Grain Mandi",
        "commodity": "Gram / Chana (चना)",
        "variety": "Desi / Dollar",
        "arrival_date": "2026-10-28",
        "min_price": 5600,
        "max_price": 6300,
        "modal_price": 5980,
        "unit": "Rs/Quintal",
        "msp": 5650,
        "trend": "up",
        "change_pct": 1.8
    },
    {
        "id": "MP-BHP-01",
        "state": "Madhya Pradesh",
        "district": "Bhopal",
        "market": "Karond Mandi",
        "commodity": "Mustard (सरसों)",
        "variety": "Pusa Bold",
        "arrival_date": "2026-10-28",
        "min_price": 5350,
        "max_price": 5850,
        "modal_price": 5620,
        "unit": "Rs/Quintal",
        "msp": 5950,
        "trend": "stable",
        "change_pct": 0.2
    },
    {
        "id": "PB-LDH-01",
        "state": "Punjab",
        "district": "Ludhiana",
        "market": "Ludhiana Grain Market",
        "commodity": "Paddy / Rice (धान)",
        "variety": "Basmati 1121 / PR 126",
        "arrival_date": "2026-10-28",
        "min_price": 3200,
        "max_price": 3950,
        "modal_price": 3650,
        "unit": "Rs/Quintal",
        "msp": 2320,
        "trend": "up",
        "change_pct": 2.8
    },
    {
        "id": "MH-NAS-01",
        "state": "Maharashtra",
        "district": "Nashik",
        "market": "Lasalgaon Mandi",
        "commodity": "Onion (प्याज)",
        "variety": "Red Garwa",
        "arrival_date": "2026-10-28",
        "min_price": 1950,
        "max_price": 2600,
        "modal_price": 2280,
        "unit": "Rs/Quintal",
        "msp": None,
        "trend": "up",
        "change_pct": 4.2
    },
    {
        "id": "MH-NAG-01",
        "state": "Maharashtra",
        "district": "Nagpur",
        "market": "Nagpur APMC",
        "commodity": "Cotton (कपास)",
        "variety": "Medium Staple BT",
        "arrival_date": "2026-10-28",
        "min_price": 6900,
        "max_price": 7650,
        "modal_price": 7320,
        "unit": "Rs/Quintal",
        "msp": 7122,
        "trend": "down",
        "change_pct": -1.2
    },
    {
        "id": "RJ-JAI-01",
        "state": "Rajasthan",
        "district": "Jaipur",
        "market": "Muhana Mandi",
        "commodity": "Tomato (टमाटर)",
        "variety": "Hybrid Desi",
        "arrival_date": "2026-10-28",
        "min_price": 1400,
        "max_price": 2200,
        "modal_price": 1850,
        "unit": "Rs/Quintal",
        "msp": None,
        "trend": "down",
        "change_pct": -5.0
    },
    {
        "id": "RJ-KOT-01",
        "state": "Rajasthan",
        "district": "Kota",
        "market": "Bhamashah Mandi Kota",
        "commodity": "Soybean",
        "variety": "JS-335",
        "arrival_date": "2026-10-28",
        "min_price": 4480,
        "max_price": 4980,
        "modal_price": 4760,
        "unit": "Rs/Quintal",
        "msp": 4892,
        "trend": "stable",
        "change_pct": 0.0
    },
    {
        "id": "UP-LKO-01",
        "state": "Uttar Pradesh",
        "district": "Lucknow",
        "market": "Dubagga Mandi",
        "commodity": "Potato (आलू)",
        "variety": "Kufri Bahar",
        "arrival_date": "2026-10-28",
        "min_price": 1300,
        "max_price": 1750,
        "modal_price": 1520,
        "unit": "Rs/Quintal",
        "msp": None,
        "trend": "up",
        "change_pct": 3.1
    },
    {
        "id": "GJ-RJK-01",
        "state": "Gujarat",
        "district": "Rajkot",
        "market": "Rajkot APMC",
        "commodity": "Groundnut (मूंगफली)",
        "variety": "GG-20",
        "arrival_date": "2026-10-28",
        "min_price": 6100,
        "max_price": 6950,
        "modal_price": 6550,
        "unit": "Rs/Quintal",
        "msp": 6783,
        "trend": "up",
        "change_pct": 1.5
    }
]

DISTRICT_WEATHER = {
    "Indore": {
        "state": "Madhya Pradesh",
        "temp": 28.5,
        "temp_min": 19.0,
        "temp_max": 31.0,
        "humidity": 58,
        "condition": "Partly Cloudy",
        "condition_hi": "आंशिक बादल",
        "rainfall_prob": 15,
        "wind_speed": 12.4,
        "soil_moisture": "Moderate (42%)",
        "spray_advisory": "Favorable: Safe to spray pesticides today afternoon.",
        "spray_advisory_hi": "अनुकूल: आज दोपहर कीटनाशक छिड़काव के लिए मौसम उपयुक्त है।",
        "irrigation_advisory": "Light irrigation recommended for Rabi preparation.",
        "irrigation_advisory_hi": "रबी की तैयारी के लिए हल्की सिंचाई की सलाह दी जाती है।",
        "forecast": [
            {"day": "Today", "day_hi": "आज", "temp": "30°C / 19°C", "condition": "Partly Cloudy", "rain": "15%"},
            {"day": "Tomorrow", "day_hi": "कल", "temp": "31°C / 20°C", "condition": "Sunny", "rain": "5%"},
            {"day": "Day 3", "day_hi": "परसों", "temp": "29°C / 18°C", "condition": "Clear Sky", "rain": "0%"},
            {"day": "Day 4", "day_hi": "4था दिन", "temp": "28°C / 17°C", "condition": "Pleasant", "rain": "10%"},
            {"day": "Day 5", "day_hi": "5वां दिन", "temp": "29°C / 18°C", "condition": "Sunny", "rain": "0%"}
        ]
    },
    "Ujjain": {
        "state": "Madhya Pradesh",
        "temp": 29.0,
        "temp_min": 19.5,
        "temp_max": 31.5,
        "humidity": 54,
        "condition": "Sunny",
        "condition_hi": "धूप",
        "rainfall_prob": 5,
        "wind_speed": 10.2,
        "soil_moisture": "Dry to Moderate",
        "spray_advisory": "Ideal spraying conditions. Wind speed is low.",
        "spray_advisory_hi": "छिड़काव के लिए आदर्श स्थिति। हवा की गति सामान्य है।",
        "irrigation_advisory": "Irrigate standing crops; soil moisture is decreasing.",
        "irrigation_advisory_hi": "खड़ी फसलों की सिंचाई करें; मिट्टी की नमी कम हो रही है।",
        "forecast": [
            {"day": "Today", "day_hi": "आज", "temp": "31°C / 19°C", "condition": "Sunny", "rain": "5%"},
            {"day": "Tomorrow", "day_hi": "कल", "temp": "32°C / 20°C", "condition": "Sunny", "rain": "0%"},
            {"day": "Day 3", "day_hi": "परसों", "temp": "30°C / 18°C", "condition": "Clear Sky", "rain": "0%"},
            {"day": "Day 4", "day_hi": "4था दिन", "temp": "29°C / 18°C", "condition": "Pleasant", "rain": "0%"},
            {"day": "Day 5", "day_hi": "5वां दिन", "temp": "30°C / 19°C", "condition": "Sunny", "rain": "0%"}
        ]
    },
    "Bhopal": {
        "state": "Madhya Pradesh",
        "temp": 27.5,
        "temp_min": 18.0,
        "temp_max": 30.0,
        "humidity": 62,
        "condition": "Hazy Sunshine",
        "condition_hi": "हल्की धुंध व धूप",
        "rainfall_prob": 20,
        "wind_speed": 11.0,
        "soil_moisture": "Good (55%)",
        "spray_advisory": "Safe for morning spraying before 11 AM.",
        "spray_advisory_hi": "सुबह 11 बजे से पहले कीटनाशक छिड़काव सुरक्षित है।",
        "irrigation_advisory": "Adequate soil moisture present. Delay irrigation by 2 days.",
        "irrigation_advisory_hi": "पर्याप्त नमी मौजूद है। सिंचाई 2 दिन टाल सकते हैं।",
        "forecast": [
            {"day": "Today", "day_hi": "आज", "temp": "30°C / 18°C", "condition": "Haze", "rain": "20%"},
            {"day": "Tomorrow", "day_hi": "कल", "temp": "29°C / 18°C", "condition": "Sunny", "rain": "10%"},
            {"day": "Day 3", "day_hi": "परसों", "temp": "28°C / 17°C", "condition": "Clear Sky", "rain": "5%"},
            {"day": "Day 4", "day_hi": "4था दिन", "temp": "28°C / 17°C", "condition": "Clear Sky", "rain": "0%"},
            {"day": "Day 5", "day_hi": "5वां दिन", "temp": "29°C / 18°C", "condition": "Sunny", "rain": "0%"}
        ]
    },
    "Ludhiana": {
        "state": "Punjab",
        "temp": 26.0,
        "temp_min": 16.5,
        "temp_max": 28.5,
        "humidity": 65,
        "condition": "Clear Sky",
        "condition_hi": "साफ आसमान",
        "rainfall_prob": 0,
        "wind_speed": 8.5,
        "soil_moisture": "Moderate",
        "spray_advisory": "Excellent for wheat field preparation and sowing sprays.",
        "spray_advisory_hi": "गेहूं की बुवाई पूर्व तैयारी और छिड़काव के लिए उत्तम।",
        "irrigation_advisory": "Apply pre-sowing irrigation (Ronak/Paleva) for wheat.",
        "irrigation_advisory_hi": "गेहूं के लिए पलेवा सिंचाई करें।",
        "forecast": [
            {"day": "Today", "day_hi": "आज", "temp": "28°C / 16°C", "condition": "Clear", "rain": "0%"},
            {"day": "Tomorrow", "day_hi": "कल", "temp": "28°C / 16°C", "condition": "Clear", "rain": "0%"},
            {"day": "Day 3", "day_hi": "परसों", "temp": "27°C / 15°C", "condition": "Pleasant", "rain": "0%"},
            {"day": "Day 4", "day_hi": "4था दिन", "temp": "26°C / 15°C", "condition": "Sunny", "rain": "0%"},
            {"day": "Day 5", "day_hi": "5वां दिन", "temp": "26°C / 14°C", "condition": "Sunny", "rain": "0%"}
        ]
    },
    "Nashik": {
        "state": "Maharashtra",
        "temp": 28.0,
        "temp_min": 18.5,
        "temp_max": 31.0,
        "humidity": 60,
        "condition": "Mostly Sunny",
        "condition_hi": "अधिकांशतः धूप",
        "rainfall_prob": 10,
        "wind_speed": 13.0,
        "soil_moisture": "Moderate",
        "spray_advisory": "Check onion nursery for thrips; spray neem oil if required.",
        "spray_advisory_hi": "प्याज नर्सरी में थ्रिप्स की जांच करें; आवश्यकतानुसार नीम तेल छिड़कें।",
        "irrigation_advisory": "Drip irrigation recommended at 4-day intervals.",
        "irrigation_advisory_hi": "ड्रिप सिंचाई 4 दिन के अंतराल पर करने की सलाह है।",
        "forecast": [
            {"day": "Today", "day_hi": "आज", "temp": "30°C / 18°C", "condition": "Sunny", "rain": "10%"},
            {"day": "Tomorrow", "day_hi": "कल", "temp": "31°C / 19°C", "condition": "Sunny", "rain": "5%"},
            {"day": "Day 3", "day_hi": "परसों", "temp": "31°C / 19°C", "condition": "Partly Cloudy", "rain": "15%"},
            {"day": "Day 4", "day_hi": "4था दिन", "temp": "30°C / 18°C", "condition": "Sunny", "rain": "0%"},
            {"day": "Day 5", "day_hi": "5वां दिन", "temp": "30°C / 18°C", "condition": "Sunny", "rain": "0%"}
        ]
    }
}

CROP_PROFILES = {
    "Wheat (गेहूं)": {
        "suitable_soils": ["Alluvial Soil (जलोढ़)", "Black Soil (काली मिट्टी)", "Clay Loam (दोमट)"],
        "season": "Rabi (रबी)",
        "sowing_time": "October to November (अक्टूबर - नवंबर)",
        "duration_days": "115-130 days",
        "water_requirement": "Medium (4-5 irrigations)",
        "npk_ratio": "120:60:40 kg/ha",
        "urea_per_acre": "65-75 kg",
        "dap_per_acre": "50 kg",
        "mop_per_acre": "25 kg",
        "expected_yield": "18-24 Quintal/acre",
        "best_varieties": ["GW-322", "Lok-1", "Sharbati (C-306)", "HD-2967", "HI-8759"],
        "guidance_en": "Deep plow field, ensure fine tilth. Apply full DAP and MOP with half Urea at sowing time. Remaining urea at first and second irrigation.",
        "guidance_hi": "खेत की गहरी जुताई कर भुरभुरी मिट्टी तैयार करें। बुवाई के समय पूरा डीएपी, पोटाश और आधी यूरिया दें। शेष यूरिया पहली व दूसरी सिंचाई पर दें।"
    },
    "Soybean (सोयाबीन)": {
        "suitable_soils": ["Black Soil (काली मिट्टी)", "Medium Heavy Soil", "Alluvial Soil (जलोढ़)"],
        "season": "Kharif (खरीफ)",
        "sowing_time": "June to July (जून - जुलाई)",
        "duration_days": "90-105 days",
        "water_requirement": "Rainfed / Medium",
        "npk_ratio": "20:60:40 kg/ha",
        "urea_per_acre": "15-20 kg",
        "dap_per_acre": "40 kg",
        "mop_per_acre": "20 kg",
        "expected_yield": "8-12 Quintal/acre",
        "best_varieties": ["JS-9560", "JS-2034", "RVS-2001-4", "NRC-37"],
        "guidance_en": "Seed treatment with Rhizobium and PSB culture is mandatory. Maintain 45cm row-to-row spacing.",
        "guidance_hi": "राइजोबियम और पीएसबी कल्चर से बीज उपचार अवश्य करें। कतार से कतार दूरी 45 सेमी रखें।"
    },
    "Gram / Chana (चना)": {
        "suitable_soils": ["Black Soil (काली मिट्टी)", "Sandy Loam (बलुई दोमट)", "Clay Loam"],
        "season": "Rabi (रबी)",
        "sowing_time": "October to November (अक्टूबर - नवंबर)",
        "duration_days": "100-115 days",
        "water_requirement": "Low (1-2 light irrigations)",
        "npk_ratio": "20:50:20 kg/ha",
        "urea_per_acre": "10-15 kg",
        "dap_per_acre": "40 kg",
        "mop_per_acre": "15 kg",
        "expected_yield": "8-12 Quintal/acre",
        "best_varieties": ["JG-11", "JG-16", "JGK-1 (Dollar)", "Vishal"],
        "guidance_en": "Do not over-irrigate. Nip terminal shoots at 30-35 days after sowing to stimulate branching.",
        "guidance_hi": "अधिक पानी न दें। बुवाई के 30-35 दिन बाद शीर्ष शाखाओं की खुटाई (निपिंग) करें जिससे अधिक शाखाएं निकलें।"
    },
    "Mustard (सरसों)": {
        "suitable_soils": ["Sandy Loam (बलुई दोमट)", "Alluvial Soil (जलोढ़)", "Clay Loam"],
        "season": "Rabi (रबी)",
        "sowing_time": "September to October (सितंबर - अक्टूबर)",
        "duration_days": "110-125 days",
        "water_requirement": "Low to Medium",
        "npk_ratio": "80:40:40 kg/ha + 20kg Sulphur",
        "urea_per_acre": "45-50 kg",
        "dap_per_acre": "35 kg",
        "mop_per_acre": "20 kg",
        "expected_yield": "7-10 Quintal/acre",
        "best_varieties": ["Pusa Bold", "Varuna", "Giriraj", "RH-749"],
        "guidance_en": "Sulphur is crucial for oil content. Apply bentonite sulphur 10 kg/acre at sowing time.",
        "guidance_hi": "तेल की मात्रा बढ़ाने के लिए सल्फर आवश्यक है। बुवाई के समय 10 किग्रा/एकड़ बेंटोनाइट सल्फर डालें।"
    },
    "Cotton (कपास)": {
        "suitable_soils": ["Deep Black Soil (गहरी काली मिट्टी)", "Alluvial Soil"],
        "season": "Kharif (खरीफ)",
        "sowing_time": "May to June (मई - जून)",
        "duration_days": "150-180 days",
        "water_requirement": "Medium to High",
        "npk_ratio": "120:60:60 kg/ha",
        "urea_per_acre": "70 kg",
        "dap_per_acre": "50 kg",
        "mop_per_acre": "35 kg",
        "expected_yield": "10-15 Quintal/acre",
        "best_varieties": ["RCH-659", "Bollgard II", "Mallika", "Kaveri Jadoo"],
        "guidance_en": "Install yellow sticky traps and pheromone traps for pink bollworm management from 45 days onwards.",
        "guidance_hi": "गुलाबी सुंडी से बचाव हेतु 45 दिन बाद पीला स्टिकी ट्रैप और फेरोमोन ट्रैप लगाएं।"
    },
    "Tomato (टमाटर)": {
        "suitable_soils": ["Sandy Loam", "Red Soil (लाल मिट्टी)", "Clay Loam"],
        "season": "Rabi / Kharif / Zaid (वर्षभर)",
        "sowing_time": "August-Sept or Nov-Dec",
        "duration_days": "90-120 days",
        "water_requirement": "Regular Drip Irrigation",
        "npk_ratio": "150:100:120 kg/ha",
        "urea_per_acre": "50 kg",
        "dap_per_acre": "65 kg",
        "mop_per_acre": "45 kg",
        "expected_yield": "120-180 Quintal/acre",
        "best_varieties": ["Abhinav (Syngenta)", "US-440", "Heemsohna", "Arka Rakshak"],
        "guidance_en": "Stake plants properly with bamboo/string. Use mulch film to conserve water and control weeds.",
        "guidance_hi": "पौधों को बांस-तार से सहारा दें। नमी संरक्षण व खरपतवार नियंत्रण हेतु मल्चिंग शीट लगाएं।"
    }
}

PEST_DISEASE_DB = [
    {
        "id": "pest_01",
        "name_en": "Tomato Early Blight (अगेती झुलसा)",
        "name_hi": "टमाटर अगेती झुलसा",
        "crop": "Tomato / Potato",
        "pathogen": "Alternaria solani (Fungus)",
        "symptoms_en": "Concentric rings/target-board spots on older leaves, yellowing margins, premature leaf drop.",
        "symptoms_hi": "निचली पत्तियों पर गोल छल्लेदार (टारगेट बोर्ड) कत्थई धब्बे, पत्तियों का पीला पड़ना और गिरना।",
        "severity": "Moderate to High",
        "organic_treatment_en": "Spray Cow urine (Gomutra) 10% + Hing solution, or Trichoderma harzianum @ 5g/liter.",
        "organic_treatment_hi": "10% गोमूत्र का छिड़काव या ट्राइकोडर्मा हरजिएनम 5 ग्राम प्रति लीटर पानी में मिलाकर छिड़कें।",
        "chemical_treatment_en": "Spray Mancozeb 75 WP @ 2.5g/liter or Azoxystrobin + Difenoconazole @ 1ml/liter.",
        "chemical_treatment_hi": "मैनकोजेब 75 WP (2.5 ग्राम/लीटर) या एज़ोक्सीस्ट्रोबिन + डाइफेनोकोनाज़ोल (1 मिली/लीटर) का छिड़काव करें।",
        "prevention_en": "Crop rotation, avoid overhead sprinkler irrigation, maintain plant spacing for air circulation.",
        "prevention_hi": "फसल चक्र अपनाएं, पौधों के ऊपर से पानी देने से बचें और पौधों के बीच उचित दूरी रखें।"
    },
    {
        "id": "pest_02",
        "name_en": "Wheat Yellow Rust (पीला रतुआ / सिंदूरिया)",
        "name_hi": "गेहूं पीला रतुआ",
        "crop": "Wheat",
        "pathogen": "Puccinia striiformis (Fungus)",
        "symptoms_en": "Yellow pustules arranged in parallel stripes on leaves. Yellow dust on fingers when touched.",
        "symptoms_hi": "पत्तियों पर पीले रंग की धारियां या दाने बनते हैं। छूने पर अंगुलियों पर हल्दी जैसा पीला पाउडर लगता है।",
        "severity": "Critical",
        "organic_treatment_en": "Early stage: Spray sour buttermilk (खट्टी छाछ) 5 liters in 100 liters water with Neem oil 5ml/L.",
        "organic_treatment_hi": "शुरुआत में 5 लीटर खट्टी छाछ 100 लीटर पानी में 5 मिली नीम तेल मिलाकर छिड़कें।",
        "chemical_treatment_en": "Spray Propiconazole 25 EC (Tilt) @ 1 ml/liter (200 ml in 200 liters water per acre) immediately.",
        "chemical_treatment_hi": "प्रोपिकोनाजोल 25 EC (टिल्ट) 1 मिली प्रति लीटर (200 मिली प्रति एकड़ 200 लीटर पानी में) तुरंत छिड़कें।",
        "prevention_en": "Grow rust-resistant varieties like DBW-187, DBW-222, GW-322. Avoid excess nitrogen fertilizer.",
        "prevention_hi": "प्रतिरोधी किस्में लगाएं। यूरिया का अत्यधिक उपयोग न करें, संतुलित पोटाश दें।"
    },
    {
        "id": "pest_03",
        "name_en": "Soybean Yellow Mosaic Virus (पीला मोज़ेक वायरस)",
        "name_hi": "सोयाबीन पीला मोज़ेक",
        "crop": "Soybean / Moong",
        "pathogen": "Whitefly Vector (Begomovirus)",
        "symptoms_en": "Irregular bright yellow and green patches on leaves, stunted plant growth, deformed pods.",
        "symptoms_hi": "पत्तियों पर अनियमित गहरे पीले और हरे रंग के चकत्ते, पौधों की वृद्धि रुकना और फलियों का सिकुड़ना।",
        "severity": "High",
        "organic_treatment_en": "Install yellow sticky traps (10-15 per acre); spray 5% Neem Seed Kernel Extract (NSKE).",
        "organic_treatment_hi": "प्रति एकड़ 10-15 पीले चिपचिपे कार्ड लगाएं; 5% नीम बीज अर्क (निंबोली काढ़ा) छिड़कें।",
        "chemical_treatment_en": "To control whitefly vector: Spray Thiamethoxam 25 WG @ 0.5g/L or Acetamiprid 20 SP @ 0.3g/L.",
        "chemical_treatment_hi": "सफेद मक्खी नियंत्रण हेतु थायमेथोक्सम 25 WG (0.5 ग्राम/लीटर) या एसिटामिप्रिड 20 SP (0.3 ग्राम/लीटर) छिड़कें।",
        "prevention_en": "Use certified seed, seed treatment with Imidacloprid, rogue out infected plants early.",
        "prevention_hi": "रोगरोधी किस्म (JS-2034) लगाएं, इमिडाक्लोप्रिड से बीज उपचार करें, रोगी पौधों को उखाड़कर नष्ट करें।"
    },
    {
        "id": "pest_04",
        "name_en": "Gram Pod Borer / Heliothis (चने की इल्ली / सुंडी)",
        "name_hi": "चने की इल्ली (घंटी छेदक)",
        "crop": "Gram / Chickpea",
        "pathogen": "Helicoverpa armigera (Insect)",
        "symptoms_en": "Caterpillar feeds on leaves during vegetative stage and bores holes into pods to eat developing grains.",
        "symptoms_hi": "इल्ली पत्तियों को खाती है और बाद में फलियों (घंटी) में छेद करके दानों को अंदर से चट कर जाती है।",
        "severity": "High",
        "organic_treatment_en": "Pheromone traps (Helilure) @ 5/acre; spray HaNPV @ 250 LE/ha or Bacillus thuringiensis (Bt) @ 2g/L.",
        "organic_treatment_hi": "फेरोमोन ट्रैप 5 प्रति एकड़ लगाएं; बीटी (Bt) पाउडर 2 ग्राम/लीटर या नीम तेल 5 मिली/लीटर छिड़कें।",
        "chemical_treatment_en": "Spray Chlorantraniliprole 18.5 SC (Coragen) @ 0.3 ml/L or Emamectin Benzoate 5 SG @ 0.5 g/L.",
        "chemical_treatment_hi": "कोराजन (क्लोरेंट्रानिलिप्रोल 18.5 SC) 0.3 मिली/लीटर या इमामेक्टिन बेंजोएट 5 SG 0.5 ग्राम/लीटर छिड़कें।",
        "prevention_en": "Plant bird perches (T-shaped bamboo sticks) @ 20/acre. Intercrop with coriander or mustard.",
        "prevention_hi": "खेत में पक्षियों के बैठने के लिए T-आकार की खूंटियां लगाएं। धनिया या सरसों की अंतर्वर्ती खेती करें।"
    },
    {
        "id": "pest_05",
        "name_en": "Healthy Crop Leaf (स्वस्थ पत्ती)",
        "name_hi": "फसल पूरी तरह स्वस्थ है",
        "crop": "All Crops",
        "pathogen": "None (No Disease Detected)",
        "symptoms_en": "Vibrant green color, intact margins, no necrotic spots or viral mottling observed.",
        "symptoms_hi": "पत्ती पूरी तरह हरी, चमकदार और विकाररहित है। कोई रोग या कीट का प्रकोप नहीं है।",
        "severity": "None",
        "organic_treatment_en": "Maintain regular nourishment with Jeevamrit or Panchagavya spray once every 15 days.",
        "organic_treatment_hi": "हर 15 दिन में जीवामृत या पंचगव्य का छिड़काव जारी रखें ताकि फसल स्वस्थ रहे।",
        "chemical_treatment_en": "No chemical treatment needed. Continue balanced fertilizer scheduling.",
        "chemical_treatment_hi": "किसी रासायनिक दवा की आवश्यकता नहीं है। संतुलित खाद और समय पर सिंचाई जारी रखें।",
        "prevention_en": "Regularly monitor field for early signs of any pest attacks.",
        "prevention_hi": "सप्ताह में एक बार फसल का निरीक्षण अवश्य करें।"
    }
]

GOV_SCHEMES = [
    {
        "name_en": "PM-KISAN Samman Nidhi",
        "name_hi": "प्रधानमंत्री किसान सम्मान निधि योजना",
        "description_en": "A central sector scheme providing income support to all landholding farmer families across India to supplement their financial needs for procuring various agricultural inputs and domestic necessities.",
        "description_hi": "यह भारत सरकार की 100% वित्तपोषित योजना है, जिसका उद्देश्य छोटे और सीमांत किसानों को बीज, खाद और कृषि उपकरण खरीदने तथा घरेलू जरूरतों को पूरा करने के लिए वित्तीय संबल प्रदान करना है।",
        "benefit_en": "₹6,000 per year directly into bank accounts in 3 equal installments of ₹2,000.",
        "benefit_hi": "सालाना ₹6,000 की प्रत्यक्ष सहायता तीन बराबर किस्तों (₹2000-₹2000) में सीधे बैंक खाते में।",
        "eligibility_en": "All landholding farmer families having cultivable land in their names.",
        "eligibility_hi": "सभी भूमिधारक किसान परिवार जिनके नाम पर खेती योग्य जमीन है।",
        "how_to_apply_en": "Apply online at pmkisan.gov.in or through nearest CSC / Patwari.",
        "how_to_apply_hi": "pmkisan.gov.in पर ऑनलाइन या नजदीकी सीएससी (CSC) केंद्र के माध्यम से आवेदन करें।"
    },
    {
        "name_en": "Pradhan Mantri Fasal Bima Yojana (PMFBY)",
        "name_hi": "प्रधानमंत्री फसल बीमा योजना",
        "description_en": "A comprehensive yield-based crop insurance scheme providing financial support and risk mitigation to farmers suffering crop loss or damage arising out of non-preventable natural risks.",
        "description_hi": "यह एक व्यापक फसल बीमा योजना है जो प्राकृतिक आपदाओं जैसे सूखा, बाढ़, ओलावृष्टि, कीट-रोग और बेमौसम बारिश से होने वाले नुकसान की भरपाई कर किसानों को वित्तीय सुरक्षा प्रदान करती है।",
        "benefit_en": "Comprehensive insurance coverage against crop failure due to drought, flood, pests at minimal premium (1.5% - 2%).",
        "benefit_hi": "सूखा, बाढ़, ओलावृष्टि व कीट रोग से फसल नुकसान पर न्यूनतम प्रीमियम (1.5% से 2%) पर पूर्ण बीमा सुरक्षा।",
        "eligibility_en": "All farmers including sharecroppers and tenant farmers growing notified crops.",
        "eligibility_hi": "अधिसूचित फसलें उगाने वाले सभी किसान व बटाईदार।",
        "how_to_apply_en": "Through bank branch while taking KCC or online at pmfby.gov.in.",
        "how_to_apply_hi": "बैंक शाखा (केसीसी के समय) या pmfby.gov.in पर ऑनलाइन।"
    },
    {
        "name_en": "Kisan Credit Card (KCC)",
        "name_hi": "किसान क्रेडिट कार्ड (KCC)",
        "description_en": "An institutional credit mechanism designed to provide timely and adequate credit to farmers for their cultivation and other farming expenses under a single window with simplified procedures.",
        "description_hi": "साहूकारों और बिचौलियों पर निर्भरता समाप्त करने हेतु सरकार द्वारा रियायती ब्याज दर पर कृषि ऋण उपलब्ध कराने की व्यवस्था, जिससे किसान समय पर खाद, बीज और कीटनाशक खरीद सकें।",
        "benefit_en": "Short-term credit for crop cultivation at subsidized interest rate of 4% per annum (with prompt repayment).",
        "benefit_hi": "खेती खर्च हेतु 4% की रियायती ब्याज दर पर ₹3 लाख तक का आसान ऋण।",
        "eligibility_en": "Individual farmers, joint borrowers, tenant farmers, self-help groups.",
        "eligibility_hi": "व्यक्तिगत किसान, काश्तकार और स्वयं सहायता समूह।",
        "how_to_apply_en": "Submit simple 1-page form at any nationalized bank or rural cooperative bank.",
        "how_to_apply_hi": "किसी भी बैंक शाखा या सहकारी समिति में 1 पेज का फॉर्म भरकर आवेदन करें।"
    },
    {
        "name_en": "Soil Health Card Scheme",
        "name_hi": "मृदा स्वास्थ्य कार्ड योजना",
        "description_en": "A nationwide scheme to assess the fertility status of agricultural soil, issuing periodic cards that advise farmers on corrective measures and balanced nutrient management to restore soil health.",
        "description_hi": "मिट्टी की उर्वरक क्षमता का विश्लेषण कर किसानों को मृदा स्वास्थ्य कार्ड प्रदान किया जाता है, जिससे वे मिट्टी की आवश्यकतानुसार यूरिया, डीएपी और सूक्ष्म पोषक तत्वों का संतुलित प्रयोग कर सकें।",
        "benefit_en": "Free soil nutrient testing (12 parameters: N, P, K, micronutrients) with tailored dosage recommendations.",
        "benefit_hi": "मिट्टी के 12 पोषक तत्वों की निशुल्क जांच व उपयुक्त खाद-उर्वरक की सटीक सिफारिश।",
        "eligibility_en": "All farmers across India.",
        "eligibility_hi": "देश के सभी किसान।",
        "how_to_apply_en": "Contact local Agriculture Department / Krishi Vigyan Kendra (KVK).",
        "how_to_apply_hi": "नजदीकी कृषि विभाग कार्यालय या कृषि विज्ञान केंद्र (KVK) से संपर्क करें।"
    }
]

BOT_FAQ = [
    {
        "keywords": ["weather", "rain", "forecast", "मौसम", "बारिश", "तापमान"],
        "answer_en": "You can check live weather forecasts, rain probability, and spraying advisories in the 'Weather Advisory' tab. Currently, conditions in Madhya Pradesh are mostly dry and favorable for Rabi field preparation.",
        "answer_hi": "आप 'मौसम सलाह' टैब में आज का मौसम, बारिश की संभावना और छिड़काव की सलाह देख सकते हैं। वर्तमान में मौसम साफ है और रबी की तैयारी के लिए बहुत अनुकूल है।"
    },
    {
        "keywords": ["mandi", "rate", "bhav", "price", "मंडी", "भाव", "दाम", "सोयाबीन", "गेहूं"],
        "answer_en": "Mandi rates are updated daily in the 'Mandi Prices' section. Currently, Soybean is trading around ₹4,800-₹5,000/Qtl, Wheat at ₹2,900/Qtl, and Chana at ₹5,980/Qtl in MP mandis.",
        "answer_hi": "'मंडी भाव' टैब में दैनिक भाव उपलब्ध हैं। वर्तमान में इंदौर-उज्जैन मंडी में सोयाबीन ₹4,800-₹5,000, गेहूं ₹2,900 और चना ₹5,980 प्रति क्विंटल बिक रहा है।"
    },
    {
        "keywords": ["pest", "disease", "insect", "worm", "कीट", "इल्ली", "रोग", "झुलसा", "दवा"],
        "answer_en": "Please click the 'AI Pest Detection' tab and upload a clear photo of your crop leaf. Our AI model will instantly identify the disease and prescribe both organic and chemical remedies.",
        "answer_hi": "कृपया 'AI कीट पहचान' टैब पर जाएं और अपनी फसल की पत्ती की तस्वीर अपलोड करें। हमारा AI मॉडल तुरंत बीमारी की पहचान कर जैविक व रासायनिक उपचार बताएगा।"
    },
    {
        "keywords": ["fertilizer", "urea", "dap", "खाद", "यूरिया", "डीएपी", "पोटाश"],
        "answer_en": "For Rabi Wheat, recommended dose per acre is 1 bag DAP + half bag MOP at sowing, followed by 1.5 bags Urea in two splits during 1st and 2nd irrigation. Use our 'Crop Advisory' calculator for your exact field size.",
        "answer_hi": "गेहूं के लिए प्रति एकड़ 1 बोरी डीएपी + आधी बोरी पोटाश बुवाई पर दें, और पहली व दूसरी सिंचाई पर डेढ़ बोरी यूरिया दो बार में दें। सटीक मात्रा के लिए 'फसल सलाह' कैलकुलेटर देखें।"
    },
    {
        "keywords": ["pm kisan", "scheme", "kcc", "योजना", "सम्मान निधि", "बीमा"],
        "answer_en": "Under PM-KISAN, farmers receive ₹6,000/year in 3 installments. KCC provides crop loans at 4% interest. PM Fasal Bima covers crop damage at 1.5-2% premium. Check the 'Govt Schemes' tab for details.",
        "answer_hi": "पीएम किसान के तहत सालाना ₹6,000 मिलते हैं। किसान क्रेडिट कार्ड से 4% पर लोन मिलता है और फसल बीमा योजना से नुकसान की भरपाई होती है। अधिक जानकारी 'सरकारी योजनाएं' टैब में देखें।"
    }
]
