"""
Eligibility Checker Evaluation Engine for Smart Krishi Mitra
Assesses farmer profile attributes against official criteria and returns matched schemes with matching reasons.
"""
from typing import Dict, Any, List
from .schemes_db import SCHEMES_EXTENDED_DB

def evaluate_farmer_eligibility(profile: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Evaluates farmer profile:
    - state: str
    - district: str
    - age: int
    - land_acres: float
    - farmer_category: str ("Marginal (< 2.5 acres)", "Small (2.5 - 5 acres)", "Medium (5 - 10 acres)", "Large (> 10 acres)", "Landless / Tenant / Sharecropper")
    - annual_income: float
    - farming_type: str ("Grain / Cereal Crops", "Horticulture / Fruits & Veg", "Organic / Natural Farming", "Animal Husbandry / Dairy / Fisheries", "Commercial / Cash Crops")
    - has_cows: bool
    - water_source: bool
    - power_grid: bool
    """
    results = []
    
    age = profile.get("age", 35)
    land = profile.get("land_acres", 2.0)
    cat = profile.get("farmer_category", "Small (2.5 - 5 acres)")
    ftype = profile.get("farming_type", "Grain / Cereal Crops")
    has_cows = profile.get("has_cows", False)
    has_water = profile.get("water_source", True)
    has_grid = profile.get("power_grid", True)
    is_tax_payer = profile.get("is_tax_payer", False)
    has_gov_job = profile.get("has_gov_job", False)

    is_smf = (land <= 5.0) or ("Small" in cat) or ("Marginal" in cat)
    is_landowner = (land > 0) and ("Landless" not in cat)

    for scheme in SCHEMES_EXTENDED_DB:
        sid = scheme["id"]
        eligible = False
        reasons_en = []
        reasons_hi = []
        cautions_en = []
        cautions_hi = []

        if sid == "pm_kisan":
            if is_landowner and not is_tax_payer and not has_gov_job:
                eligible = True
                reasons_en.append("You own agricultural land registered in land records.")
                reasons_hi.append("आपके पास अपने नाम पंजीकृत कृषि भूमि है।")
                reasons_en.append("You do not fall under the statutory income tax or constitutional post exclusions.")
                reasons_hi.append("आप आयकरदाता अथवा संवैधानिक पद धारक अपात्र श्रेणी में नहीं आते।")
            else:
                if not is_landowner:
                    cautions_en.append("Requires cultivable land registered in state revenue records.")
                    cautions_hi.append("राजस्व अभिलेखों में अपने नाम भूमि दर्ज होना अनिवार्य है।")
                if is_tax_payer or has_gov_job:
                    cautions_en.append("Excluded due to income tax payer or government employment status.")
                    cautions_hi.append("आयकरदाता अथवा सरकारी सेवा में होने के कारण अपात्र।")

        elif sid == "pmfby":
            if is_landowner or ("Tenant" in cat) or ("Sharecropper" in cat):
                eligible = True
                reasons_en.append("Available to all farmers and sharecroppers cultivating notified crops.")
                reasons_hi.append("अधिसूचित फसलें उगाने वाले सभी भू-स्वामी व काश्तकार किसान पात्र हैं।")
            else:
                cautions_en.append("Requires verified crop cultivation in state notified areas.")
                cautions_hi.append("अधिसूचित क्षेत्र में फसल बुवाई सत्यापन अनिवार्य है।")

        elif sid == "kcc":
            if is_landowner or ("Tenant" in cat) or ("Sharecropper" in cat) or ("Dairy" in ftype) or ("Animal" in ftype):
                eligible = True
                reasons_en.append("You qualify for subsidized 4% crop and allied agricultural working credit.")
                reasons_hi.append("आप 4% की रियायती ब्याज दर पर कृषि व पशुपालन ऋण हेतु पात्र हैं।")

        elif sid == "pmksy":
            if is_landowner and has_water:
                eligible = True
                if is_smf:
                    reasons_en.append("Eligible for higher 55% micro-irrigation (Drip/Sprinkler) subsidy as a Small/Marginal Farmer.")
                    reasons_hi.append("छोटे/सीमांत किसान होने के कारण 55% उच्च ड्रिप/स्प्रिंकलर सब्सिडी के पात्र।")
                else:
                    reasons_en.append("Eligible for 45% micro-irrigation subsidy.")
                    reasons_hi.append("सूक्ष्म सिंचाई हेतु 45% सरकारी अनुदान के पात्र।")
            else:
                if not has_water:
                    cautions_en.append("Requires an existing functional water source (borewell/well/pond) on farm.")
                    cautions_hi.append("खेत पर कार्यशील जल स्रोत (बोरवेल/कुआं) होना अनिवार्य है।")

        elif sid == "shc":
            if is_landowner:
                eligible = True
                reasons_en.append("All landholding farmers receive free recurring scientific soil health testing.")
                reasons_hi.append("सभी भूमिधारक किसान निशुल्क 12-पोषक तत्व मिट्टी परीक्षण रिपोर्ट के पात्र हैं।")

        elif sid == "pmkmy":
            if is_smf and (18 <= age <= 40) and not is_tax_payer and not has_gov_job:
                eligible = True
                reasons_en.append(f"Age {age} falls inside the mandatory 18-40 entry window.")
                reasons_hi.append(f"आपकी आयु {age} वर्ष निर्धारित 18-40 वर्ष की प्रवेश सीमा में है।")
                reasons_en.append("Landholding is within the 2-hectare (5 acres) Small & Marginal ceiling.")
                reasons_hi.append("आपकी भूमि 2 हेक्टेयर (5 एकड़) की निर्धारित सीमा के भीतर है।")
            else:
                if age > 40:
                    cautions_en.append(f"Entry age limit is strictly 18 to 40 years (Current age: {age}).")
                    cautions_hi.append(f"प्रवेश आयु सीमा 18 से 40 वर्ष है (आपकी आयु: {age} वर्ष)।")
                if not is_smf:
                    cautions_en.append("Exclusively meant for Small and Marginal Farmers owning up to 2 hectares.")
                    cautions_hi.append("यह योजना केवल 2 हेक्टेयर तक जमीन वाले छोटे किसानों हेतु है।")

        elif sid == "aif":
            if is_landowner or ("Start-up" in cat) or ("Group" in cat):
                eligible = True
                reasons_en.append("Qualifies for 3% interest subvention up to ₹2 Crore for setting up post-harvest storage or processing units.")
                reasons_hi.append("गोदाम, कोल्ड स्टोर व प्रसंस्करण इकाई लगाने हेतु ₹2 करोड़ तक 3% ब्याज छूट के पात्र।")

        elif sid == "nmnf":
            if is_landowner and (("Organic" in ftype) or has_cows or is_smf):
                eligible = True
                reasons_en.append("High priority for cluster-based natural farming adoption with financial incentive.")
                reasons_hi.append("प्राकृतिक खेती क्लस्टर में ₹4,000/एकड़ प्रोत्साहन राशि व प्रमाणीकरण हेतु पात्र।")
                if has_cows:
                    reasons_en.append("Indigenous cow ownership provides top tier selection preference.")
                    reasons_hi.append("देसी गाय का स्वामित्व होने से चयन में सर्वोच्च वरीयता।")

        elif sid == "pm_kusum":
            if is_landowner and has_water:
                eligible = True
                if not has_grid:
                    reasons_en.append("High suitability for Component B: Standalone off-grid Solar Pump with 60% subsidy.")
                    reasons_hi.append("घटक-बी के तहत 60% सब्सिडी पर स्टैंडअलोन सोलर पंप हेतु अत्यधिक उपयुक्त।")
                else:
                    reasons_en.append("Eligible for Component C: Solarization of existing electric pump to sell surplus power.")
                    reasons_hi.append("घटक-सी के तहत मौजूदा बिजली पंप को सोलर में बदलने व अतिरिक्त बिजली बेचने के पात्र।")

        elif sid == "smam":
            if is_landowner:
                eligible = True
                rate = "50%" if is_smf else "40%"
                reasons_en.append(f"Eligible for {rate} direct subsidy on modern agricultural machinery and tractors.")
                reasons_hi.append(f"आधुनिक कृषि यंत्रों व ट्रैक्टर पर {rate} सीधी सरकारी सब्सिडी के पात्र।")

        elif sid == "rkvy":
            eligible = True
            reasons_en.append("Eligible to participate in district-specific farm infrastructure and seed production subsidies.")
            reasons_hi.append("जिले की स्थानीय कृषि विकास परियोजनाओं व बीज उत्पादन अनुदान हेतु पात्र।")

        results.append({
            "scheme": scheme,
            "is_eligible": eligible,
            "reasons_en": reasons_en,
            "reasons_hi": reasons_hi,
            "cautions_en": cautions_en,
            "cautions_hi": cautions_hi
        })

    # Sort eligible schemes first
    results.sort(key=lambda x: 0 if x["is_eligible"] else 1)
    return results
