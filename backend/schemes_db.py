"""
Smart Krishi Mitra - Comprehensive Verified Government Schemes Database
Each scheme includes complete verified details:
1. Scheme Name
2. Scheme Overview
3. Objectives
4. Eligibility Criteria
5. Benefits
6. Required Documents
7. How to Apply (Online & Offline)
8. Official Website
9. Application Status Checking
10. Important Conditions & Exclusions
11. Last Verified Date & Active Status
"""

SCHEMES_EXTENDED_DB = [
    {
        "id": "pm_kisan",
        "name_en": "Pradhan Mantri Kisan Samman Nidhi (PM-KISAN)",
        "name_hi": "प्रधानमंत्री किसान सम्मान निधि योजना (PM-KISAN)",
        "icon": "🌾",
        "status": "Active",
        "status_hi": "सक्रिय (Active)",
        "last_verified": "November 2026",
        "category": "Direct Income Support",
        "short_desc_en": "Provides guaranteed financial assistance of ₹6,000 per year in 3 equal installments to landholding farmer families.",
        "short_desc_hi": "भूमिधारक किसान परिवारों को ₹6,000 प्रतिवर्ष 3 समान किस्तों (₹2000-₹2000) में प्रत्यक्ष बैंक खाते (DBT) में आर्थिक सहायता।",
        "eligibility_summary_en": "All landholding farmer families with cultivable land registered in state land records. Aadhaar e-KYC and land seeding mandatory.",
        "eligibility_summary_hi": "सभी भूमिधारक किसान परिवार जिनके नाम कृषि योग्य भूमि है। आधार ई-केवाईसी एवं भू-अभिलेख सीडिंग अनिवार्य है।",
        "main_benefits_en": "₹6,000 annually credited directly via DBT in 3 installments every 4 months (April-July, August-November, December-March).",
        "main_benefits_hi": "सालाना ₹6,000 तीन किस्तों में (प्रत्येक 4 माह में ₹2,000) सीधे आधार लिंक्ड बैंक खाते में अंतरित।",
        
        # 10 Detailed Sections
        "overview_en": "PM-KISAN is a 100% Central Sector Scheme operational since December 2018. It provides direct income support to small and marginal farmer families to fulfill their agricultural input expenses (seeds, fertilizers, fuel) and domestic needs.",
        "overview_hi": "पीएम-किसान योजना दिसंबर 2018 से लागू केंद्र सरकार की 100% वित्तपोषित योजना है। इसका उद्देश्य सभी किसान परिवारों को कृषि आदान (बीज, खाद, सिंचाई) खरीदने और आजीविका खर्चों में वित्तीय संबल प्रदान करना है।",
        
        "objectives_en": "1. Provide supplemental income support to all landholding farmer families.\n2. Prevent farmers from falling into the debt trap of non-institutional moneylenders.\n3. Ensure timely availability of capital before sowing seasons (Kharif and Rabi).",
        "objectives_hi": "1. सभी पात्र किसान परिवारों को पूरक आय सहायता उपलब्ध कराना।\n2. किसानों को निजी साहूकारों के कर्ज के चंगुल से बचाना।\n3. रबी एवं खरीफ बुवाई से ठीक पहले खाद-बीज हेतु नकदी सुनिश्चित करना।",
        
        "eligibility_en": "• Farmer family must own cultivable agricultural land registered in their name in State Revenue records.\n• Mandatory Aadhaar-linked active bank account.\n• Mandatory e-KYC completed on PM-KISAN portal (via OTP or Biometric CSC).\n• Land records (Khasra/Khatauni) must be digitally verified and seeded.\n• Both small/marginal and large individual landholders qualify.",
        "eligibility_hi": "• किसान परिवार के नाम राज्य भू-अभिलेख में खेती योग्य जमीन दर्ज होनी चाहिए।\n• बैंक खाता आधार से लिंक और डीबीटी (DBT) सक्रिय होना अनिवार्य है।\n• पीएम-किसान पोर्टल पर ओटीपी या बायोमेट्रिक सीएससी (CSC) से ई-केवाईसी पूर्ण होना आवश्यक है।\n• खसरा-खतौनी का डिजिटल सत्यापन और भूमि सीडिंग (Land Seeding) होना चाहिए।",
        
        "benefits_en": "• ₹6,000 per year transferred directly to the farmer's bank account in 3 equal installments of ₹2,000.\n• 100% transparent digital transfer without middlemen.\n• Priority access to Kisan Credit Card (KCC) and PM Kisan Maandhan Pension Scheme.",
        "benefits_hi": "• ₹6,000 प्रति वर्ष 3 किस्तों में (₹2,000 प्रत्येक) सीधे बैंक खाते में।\n• बिना बिचौलियों के पारदर्शी डीबीटी ट्रांसफर।\n• किसान क्रेडिट कार्ड (KCC) और किसान मानधन पेंशन योजना से स्वतः आसान जुड़ाव।",
        
        "documents_en": "1. Aadhaar Card (linked with mobile number)\n2. Land ownership record (Khatauni / Khasra copy / Jamabandi / 7/12 extract)\n3. Bank Account Passbook (Aadhaar NPCI mapped)\n4. Active Mobile Number for OTP\n5. Citizenship / Identity proof",
        "documents_hi": "1. आधार कार्ड (मोबाइल नंबर से लिंक)\n2. जमीन के दस्तावेज (खसरा, खतौनी या जमाबंदी नकल)\n3. बैंक पासबुक (आधार एनपीसीआई / डीबीटी सक्रिय)\n4. सक्रिय मोबाइल नंबर\n5. नागरिकता पहचान पत्र",
        
        "how_to_apply_en": "Online Process:\n1. Visit pmkisan.gov.in and click 'New Farmer Registration'.\n2. Enter Aadhaar number, mobile number, and select your state.\n3. Verify OTP, fill state, district, sub-district, block, and village.\n4. Enter land record details (Khata / Khasra No., area in hectares) and upload land documents.\n5. Submit for verification by local Patwari / Nodal Officer.\n\nOffline Process:\nVisit nearest Common Service Centre (CSC) or District Agriculture Office with land papers and Aadhaar for biometric enrollment.",
        "how_to_apply_hi": "ऑनलाइन प्रक्रिया:\n1. आधिकारिक पोर्टल pmkisan.gov.in पर जाएं और 'New Farmer Registration' पर क्लिक करें।\n2. आधार नंबर, मोबाइल नंबर दर्ज करें और अपना राज्य चुनें।\n3. ओटीपी सत्यापित करें, जिला, तहसील, ब्लॉक और गांव का चयन करें।\n4. खसरा/खतौनी नंबर और जमीन का रकबा भरकर दस्तावेज अपलोड करें।\n5. पटवारी/कृषि अधिकारी सत्यापन हेतु आवेदन सबमिट करें।\n\nऑफलाइन प्रक्रिया:\nनजदीकी सीएससी (CSC) जनसेवा केंद्र या ब्लॉक कृषि अधिकारी कार्यालय में जमीन के कागजात और आधार ले जाकर बायोमेट्रिक आवेदन करें।",
        
        "official_website": "https://pmkisan.gov.in",
        
        "status_check_en": "Visit pmkisan.gov.in > Click 'Know Your Status' > Enter your Registration Number or Aadhaar Number + Captcha > View complete payment history, e-KYC status, and land seeding status.",
        "status_check_hi": "pmkisan.gov.in पर जाएं > 'Know Your Status' पर क्लिक करें > अपना रजिस्ट्रेशन नंबर या आधार नंबर दर्ज करें > किस्त भुगतान, ई-केवाईसी और लैंड सीडिंग की स्थिति तुरंत देखें।",
        
        "conditions_en": "Exclusions:\n• Institutional landholders.\n• Present or retired government employees / officers (Central/State/PSUs/Autonomous bodies), except Class IV/Multi-Tasking Staff.\n• Persons who paid Income Tax in last assessment year.\n• Constitutional post holders, Ministers, MPs, MLAs, Mayors, District Panchayat Chairpersons.\n• Professionals like Doctors, Engineers, Lawyers, Chartered Accountants, Architects.\n• Pensioners receiving ₹10,000 or more monthly pension (excluding Class IV).",
        "conditions_hi": "अपात्र श्रेणियां (Exclusions):\n• संस्थागत भूमिधारक (कंपनियां/ट्रस्ट)।\n• वर्तमान या पूर्व सरकारी कर्मचारी/अधिकारी (चतुर्थ श्रेणी कर्मचारियों को छोड़कर)।\n• पिछले वित्तीय वर्ष में आयकर (Income Tax) भरने वाले व्यक्ति।\n• संवैधानिक पदों पर आसीन व्यक्ति, सांसद, विधायक, मंत्री, जिला पंचायत अध्यक्ष।\n• पेशेवर डॉक्टर, इंजीनियर, वकील, सीए और आर्किटेक्ट।\n• ₹10,000 या अधिक मासिक पेंशन पाने वाले सेवानिवृत्त कर्मचारी।"
    },

    {
        "id": "pmfby",
        "name_en": "Pradhan Mantri Fasal Bima Yojana (PMFBY)",
        "name_hi": "प्रधानमंत्री फसल बीमा योजना (PMFBY)",
        "icon": "🛡️",
        "status": "Active",
        "status_hi": "सक्रिय (Active)",
        "last_verified": "November 2026",
        "category": "Crop Insurance",
        "short_desc_en": "Comprehensive yield-based crop insurance protecting farmers against non-preventable natural risks, drought, flood, and pests at minimal farmer premium.",
        "short_desc_hi": "प्राकृतिक आपदाओं (सूखा, बाढ़, कीट, ओलावृष्टि) से फसल नुकसान पर न्यूनतम प्रीमियम (1.5% से 2%) पर व्यापक सुरक्षा बीमा।",
        "eligibility_summary_en": "All farmers growing notified crops in notified areas, including sharecroppers and tenant farmers with valid tenancy agreements.",
        "eligibility_summary_hi": "अधिसूचित क्षेत्रों में अधिसूचित फसलें उगाने वाले सभी किसान, बटाईदार व काश्तकार।",
        "main_benefits_en": "Full sum insured payout for localized calamities, prevented sowing, post-harvest losses; Farmer pays only 1.5% (Rabi), 2.0% (Kharif), 5.0% (Commercial).",
        "main_benefits_hi": "फसल क्षति पर सीधे बैंक खाते में क्लेम। किसान प्रीमियम केवल 1.5% (रबी), 2.0% (खरीफ), 5.0% (बागवानी)।",
        
        "overview_en": "Launched in 2016 by the Ministry of Agriculture & Farmers Welfare, PMFBY provides comprehensive crop risk coverage from pre-sowing to post-harvest against unpreventable natural perils.",
        "overview_hi": "वर्ष 2016 में शुरू की गई यह योजना बुवाई से पूर्व से लेकर कटाई के बाद तक के सभी प्राकृतिक जोखिमों (बाढ़, सूखा, तूफान, ओला, कीट प्रकोप) के विरुद्ध व्यापक आर्थिक बीमा सुरक्षा देती है।",
        
        "objectives_en": "1. Provide financial support to farmers suffering crop loss/damage from unforeseen natural events.\n2. Stabilize farmer income to ensure continuity in agricultural activities.\n3. Encourage adoption of progressive, modern agricultural practices.\n4. Protect farmers from catastrophic climate shocks.",
        "objectives_hi": "1. प्राकृतिक आपदाओं से फसल नुकसान पर किसानों को तत्काल आर्थिक संबल देना।\n2. किसानों की आय को स्थिर रखना ताकि वे खेती जारी रख सकें।\n3. आधुनिक तकनीकों व उन्नत बीजों के प्रयोग को प्रोत्साहित करना।\n4. जलवायु परिवर्तन के जोखिमों से किसानों की रक्षा करना।",
        
        "eligibility_en": "• All farmers growing notified crops in areas notified by the State Government.\n• Both loanee farmers (taking KCC crop loans) and non-loanee farmers are eligible.\n• Sharecroppers and tenant farmers eligible with land owner agreement or sowing certificate from Patwari.\n• Must enroll before the seasonal cutoff deadline announced by State Government.",
        "eligibility_hi": "• राज्य सरकार द्वारा अधिसूचित क्षेत्र में अधिसूचित फसल बोने वाले सभी किसान।\n• केसीसी (KCC) ऋण लेने वाले और बिना ऋण वाले (Non-loanee) दोनों किसान पात्र हैं।\n• बटाईदार और किराएदार किसान पटवारी/ग्रामसेवक के बुवाई प्रमाण-पत्र के साथ पात्र हैं।\n• राज्य सरकार द्वारा घोषित निर्धारित अंतिम तिथि से पूर्व आवेदन अनिवार्य है।",
        
        "benefits_en": "• Minimal farmer share: Maximum 2.0% for Kharif crops, 1.5% for Rabi crops, and 5.0% for Annual Commercial / Horticultural crops.\n• The remaining balance of the premium is paid 50:50 by Central and State Governments.\n• Covers Prevented Sowing / Planting risk, Mid-season adversity, Localized calamities (hailstorm, landslide), and Post-harvest losses (up to 14 days after harvest for drying crops).\n• Claim settlement directly into farmer's bank account via DBT.",
        "benefits_hi": "• नाममात्र का प्रीमियम: खरीफ फसलों पर 2%, रबी पर 1.5%, और बागवानी फसलों पर 5%। शेष प्रीमियम केंद्र व राज्य सरकार भरती है।\n• बुवाई न कर पाने, खड़ी फसल में नुकसान, ओलावृष्टि, बादल फटने तथा कटाई के 14 दिन बाद तक खेत में रखी फसल के नुकसान पर पूर्ण क्लेम।\n• फसल कटाई प्रयोग (CCE) और उपग्रह रिमोट सेंसिंग से पारदर्शी मूल्यांकन।",
        
        "documents_en": "1. Aadhaar Card\n2. Land Record Document (Khasra / Khatauni / B-1 / Record of Rights)\n3. Sowing Certificate / Crop Sowing Declaration signed by Patwari/Sarpanch\n4. Bank Passbook / Account statement showing IFSC\n5. Tenant farmer agreement (if applicable)\n6. Cancelled cheque",
        "documents_hi": "1. आधार कार्ड\n2. जमीन के दस्तावेज (खसरा/खतौनी नकल / बी-1 नकल)\n3. फसल बुवाई प्रमाण पत्र (पटवारी/कृषि विस्तार अधिकारी द्वारा सत्यापित)\n4. बैंक पासबुक की प्रति (आईएफएससी कोड सहित)\n5. बटाईदार अनुबंध पत्र (यदि लागू हो)\n6. बैंक का कैंसिल्ड चेक",
        
        "how_to_apply_en": "Online Process:\n1. Visit pmfby.gov.in > Click 'Farmer Corner' > Select 'Guest Farmer' or Register.\n2. Enter personal and Aadhaar details.\n3. Enter crop details, sowing date, survey number, and land area.\n4. Upload land records, sowing declaration, and bank passbook.\n5. Pay the nominal farmer premium online through Netbanking/Debit Card/UPI.\n\nOffline Process:\nApply through your local Bank Branch (where you hold KCC) or nearest CSC (Common Service Centre) before the seasonal cutoff date.",
        "how_to_apply_hi": "ऑनलाइन प्रक्रिया:\n1. पोर्टल pmfby.gov.in पर जाएं > 'Farmer Corner' चुनें और रजिस्टर करें।\n2. अपनी व्यक्तिगत जानकारी, आधार और बैंक विवरण दर्ज करें।\n3. फसल का नाम, बुवाई तिथि, खसरा संख्या और रकबा दर्ज करें।\n4. खसरा नकल, बुवाई प्रमाण पत्र और बैंक पासबुक अपलोड करें।\n5. अपना 1.5%-2% प्रीमियम यूपीआई/नेटबैंकिंग से ऑनलाइन जमा करें और रसीद प्राप्त करें।\n\nऑफलाइन प्रक्रिया:\nअपनी बैंक शाखा (जहां केसीसी खाता है) या नजदीकी सीएससी जनसेवा केंद्र पर जाकर अंतिम तिथि से पहले फॉर्म जमा करें।",
        
        "official_website": "https://pmfby.gov.in",
        
        "status_check_en": "Visit pmfby.gov.in > Click 'Application Status' > Enter your Application / Policy Number > View processing stage and claim approval details.",
        "status_check_hi": "pmfby.gov.in पर जाएं > 'Application Status' पर क्लिक करें > अपनी आवेदन/पॉलिसी संख्या दर्ज करें > बीमा आवेदन व क्लेम की स्थिति देखें।",
        
        "conditions_en": "Important Rules:\n• Losses due to war, nuclear risks, malicious damage, and preventable pests/diseases through farmer negligence are excluded.\n• In case of localized calamity (hailstorm/flood), the farmer must report the loss within 72 hours via the Crop Insurance App, helpline 14447, or local agriculture officer.\n• Crop cut-off dates are strictly enforced; applications submitted post-deadline are rejected.",
        "conditions_hi": "महत्वपूर्ण नियम एवं शर्तें:\n• युद्ध, परमाणु जोखिम, दुर्भावनापूर्ण क्षति या किसान की लापरवाही से उत्पन्न कीट प्रकोप योजना में शामिल नहीं हैं।\n• स्थानीयकृत आपदा (ओलावृष्टि/जलभराव) की स्थिति में किसान को 72 घंटे के भीतर फसल बीमा ऐप, टोल-फ्री 14447 या कृषि अधिकारी को सूचित करना अनिवार्य है।\n• अंतिम तिथि (Cut-off date) के बाद प्राप्त आवेदनों को अस्वीकार कर दिया जाता है।"
    },

    {
        "id": "kcc",
        "name_en": "Kisan Credit Card (KCC) Scheme",
        "name_hi": "किसान क्रेडिट कार्ड (KCC) योजना",
        "icon": "💳",
        "status": "Active",
        "status_hi": "सक्रिय (Active)",
        "last_verified": "November 2026",
        "category": "Agricultural Credit",
        "short_desc_en": "Provides institutional short-term credit to farmers for crop cultivation, animal husbandry, and fisheries at a subsidized effective interest rate of 4% per annum.",
        "short_desc_hi": "खेती, पशुपालन व मत्स्य पालन हेतु ₹3 लाख तक का आसान ऋण 4% की अत्यंत सस्ती रियायती ब्याज दर पर।",
        "eligibility_summary_en": "Individual owner-cultivators, tenant farmers, oral lessees, sharecroppers, SHGs, and JLGs engaged in agriculture, dairy, poultry, or fisheries.",
        "eligibility_summary_hi": "सभी किसान, काश्तकार, बटाईदार, पशुपालक, मत्स्यपालक एवं स्वयं सहायता समूह।",
        "main_benefits_en": "Subsidized interest rate: Base rate 9% - 2% Govt Subvention - 3% Prompt Repayment Incentive = Net 4% per annum. No collateral required up to ₹1.60 Lakh.",
        "main_benefits_hi": "प्रभावी ब्याज दर केवल 4% प्रतिवर्ष (समय पर भुगतान करने पर)। बिना किसी गारंटी/बंधक (Collateral-free) ₹1.60 लाख तक ऋण।",
        
        "overview_en": "Introduced by NABARD and RBI, KCC provides farmers with flexible, timely, and single-window credit to meet agricultural cultivation costs, post-harvest expenses, and maintenance of farm assets.",
        "overview_hi": "नाबार्ड और रिजर्व बैंक द्वारा शुरू की गई यह योजना किसानों को बिना किसी जटिल कागजी कार्रवाई के खेती खर्च, बीज-खाद खरीद और घरेलू जरूरतों हेतु आसान बैंक ऋण उपलब्ध कराती है।",
        
        "objectives_en": "1. Meet the short-term credit requirements for cultivation of crops.\n2. Finance post-harvest expenses and produce marketing loans.\n3. Fund consumption requirements of farmer household.\n4. Working capital for maintenance of farm assets and activities allied to agriculture (dairy, poultry, fisheries).",
        "objectives_hi": "1. फसल बुवाई, जुताई और कीटनाशक खरीद हेतु समय पर नकद ऋण देना।\n2. साहूकारों के 24-36% भारी ब्याज से किसानों को मुक्त करना।\n3. पशुपालन, दुग्ध उत्पादन और मछली पालन हेतु कार्यशील पूंजी देना।\n4. फसल कटाई के बाद माल सुरक्षित रखने हेतु भंडारण ऋण देना।",
        
        "eligibility_en": "• Individual/Joint borrowers who are owner-cultivators.\n• Tenant farmers, oral lessees, and sharecroppers.\n• Self Help Groups (SHGs) or Joint Liability Groups (JLGs) of farmers.\n• Farmers engaged in Animal Husbandry, Dairy, Poultry, Sheep/Goat rearing, and Fisheries are eligible for working capital loans up to ₹2 Lakh.",
        "eligibility_hi": "• जमीन के मालिक व्यक्तिगत या संयुक्त किसान।\n• पट्टेदार किसान, बटाईदार और काश्तकार।\n• स्वयं सहायता समूह (SHG) या संयुक्त देयता समूह (JLG)।\n• पशुपालक (गाय, भैंस, बकरी) एवं मछलीपालक किसान भी ₹2 लाख तक के कार्यशील ऋण हेतु पात्र हैं।",
        
        "benefits_en": "• Subsidized Interest: Standard interest rate is 9%. Government provides 2% Interest Subvention, and an additional 3% Prompt Repayment Incentive, bringing effective interest to just 4% per annum.\n• Collateral-free limit: No mortgage or security required for loans up to ₹1.60 Lakh (extendable to ₹3 Lakh under tie-up arrangements).\n• Flexible revolving credit facility with unlimited withdrawals and repayments within the sanctioned credit limit.\n• Credit card/ATM-enabled RuPay Kisan Card for easy withdrawals at rural ATMs.",
        "benefits_hi": "• 4% रियायती ब्याज दर (यदि किसान समय पर कर्ज चुकाता है)।\n• ₹1.60 लाख तक के ऋण पर कोई जमीन बंधक या गारंटी की जरूरत नहीं।\n• एटीएम सक्षम रूपे किसान क्रेडिट कार्ड (RuPay KCC) जिससे किसी भी एटीएम से 24x7 पैसे निकाले जा सकते हैं।\n• 5 वर्ष की वैधता के साथ वार्षिक क्रेडिट सीमा में 10% की स्वतः वृद्धि।",
        
        "documents_en": "1. Duly completed 1-page simplified KCC Application Form\n2. Identity proof: Aadhaar Card / Voter ID / PAN Card\n3. Address proof: Aadhaar Card / Electricity Bill\n4. Land revenue record certified by Patwari (Khatauni / Khasra copy / 7-12 extract)\n5. Crop pattern declaration (crops grown and acreage)\n6. Passport-sized photographs",
        "documents_hi": "1. 1-पेज का सरल केसीसी (KCC) आवेदन पत्र\n2. पहचान पत्र: आधार कार्ड / मतदाता पहचान पत्र / पैन कार्ड\n3. निवास प्रमाण पत्र: आधार कार्ड / राशन कार्ड\n4. पटवारी द्वारा प्रमाणित भूमि रिकॉर्ड (खसरा, खतौनी, जमाबंदी प्रति)\n5. बोई गई फसलों का घोषणा पत्र\n6. 2 पासपोर्ट साइज फोटो",
        
        "how_to_apply_en": "Online Process:\n1. Apply via your bank's official portal (e.g., SBI YONO Krishi, PNB, Bank of Baroda) or PM-KISAN portal (KCC integration).\n2. Fill online farmer profile and upload revenue record copy.\n\nOffline Process:\n1. Download the simplified 1-page KCC form from agricoop.nic.in or collect from any commercial bank, Regional Rural Bank (RRB), or Primary Agricultural Credit Society (PACS).\n2. Attach Aadhaar, land record copy, and submit to the nearest bank branch.\n3. Bank must sanction KCC within 14 working days as per RBI guidelines.",
        "how_to_apply_hi": "ऑनलाइन प्रक्रिया:\n1. अपने बैंक के कृषि पोर्टल (जैसे SBI YONO Krishi) या pmkisan.gov.in पर जाएं।\n2. आधार नंबर डालकर केसीसी विकल्प चुनें और आवेदन भरें।\n\nऑफलाइन प्रक्रिया:\n1. नजदीकी बैंक शाखा, ग्रामीण बैंक (RRB) या प्राथमिक कृषि सहकारी समिति (PACS/सोसाइटी) से 1-पेज का फॉर्म लें।\n2. आधार कार्ड और खतौनी की नकल संलग्न कर जमा करें।\n3. आरबीआई नियमानुसार बैंक को 14 दिनों के भीतर केसीसी जारी करना अनिवार्य है।",
        
        "official_website": "https://agricoop.nic.in",
        
        "status_check_en": "Contact your loan branch with your loan application reference number or check net banking / SMS alerts on registered mobile.",
        "status_check_hi": "अपनी बैंक शाखा में आवेदन पावती रसीद लेकर जाएं या पंजीकृत मोबाइल पर प्राप्त एसएमएस/नेटबैंकिंग से स्थिति जानें।",
        
        "conditions_en": "Important Rules:\n• The 3% Prompt Repayment Incentive is strictly applicable only if the farmer repays the loan within 1 year of disbursal. If repayment is delayed, interest rate increases to 7% or 9%.\n• Total loan ceiling under subsidized interest subvention is ₹3 Lakh per farmer.",
        "conditions_hi": "महत्वपूर्ण नियम एवं शर्तें:\n• 3% शीघ्र पुनर्भुगतान प्रोत्साहन (Incentive) केवल तभी लागू होता है जब किसान 1 वर्ष के भीतर ऋण चुका देता है। देरी होने पर ब्याज दर 7% या 9% हो जाती है।\n• रियायती ब्याज छूट के तहत कुल ऋण सीमा प्रति किसान अधिकतम ₹3 लाख है।"
    },

    {
        "id": "pmksy",
        "name_en": "Pradhan Mantri Krishi Sinchayee Yojana (PMKSY) - Per Drop More Crop",
        "name_hi": "प्रधानमंत्री कृषि सिंचाई योजना (PMKSY) - प्रति बूंद अधिक फसल",
        "icon": "💧",
        "status": "Active",
        "status_hi": "सक्रिय (Active)",
        "last_verified": "November 2026",
        "category": "Irrigation & Water Efficiency",
        "short_desc_en": "Provides 45% to 55% financial subsidies to farmers for installing precision Micro-Irrigation systems (Drip and Sprinkler irrigation).",
        "short_desc_hi": "ड्रिप (टपक) एवं स्प्रिंकलर (फव्वारा) सिंचाई प्रणाली लगाने हेतु किसानों को 45% से 55% तक की सरकारी सब्सिडी।",
        "eligibility_summary_en": "All landholding farmers with an assured water source and pump set. Higher subsidy for Small & Marginal farmers.",
        "eligibility_summary_hi": "खेती योग्य भूमि और सुनिश्चित जल स्रोत (बोरवेल/कुआं) रखने वाले सभी किसान। छोटे व सीमांत किसानों को अतिरिक्त अनुदान।",
        "main_benefits_en": "55% subsidy for Small & Marginal Farmers, 45% subsidy for other farmers on micro-irrigation equipment up to 5 hectares per beneficiary.",
        "main_benefits_hi": "छोटे/सीमांत किसानों को 55% तथा अन्य किसानों को 45% सब्सिडी। पानी में 40-50% बचत व पैदावार में 30-40% वृद्धि।",
        
        "overview_en": "PMKSY was launched with the vision of 'Har Khet Ko Pani' (Water to every field) and improving farm water use efficiency through 'More Crop Per Drop' (micro-irrigation via Drip and Sprinklers).",
        "overview_hi": "यह योजना 'हर खेत को पानी' और 'प्रति बूंद अधिक फसल' (More Crop Per Drop) के राष्ट्रीय संकल्प के साथ शुरू की गई है, जिससे बूंद-बूंद सिंचाई और फव्वारा पद्धति से जल संरक्षण हो सके।",
        
        "objectives_en": "1. Enhance water productivity in agriculture through precision micro-irrigation systems.\n2. Promote fertigation to reduce fertilizer wastage and input cost.\n3. Expand cultivable area under assured irrigation in dryland and rainfed zones.\n4. Prevent depletion of precious groundwater aquifers.",
        "objectives_hi": "1. सूक्ष्म सिंचाई (ड्रिप व स्प्रिंकलर) से पानी की एक-एक बूंद का कुशल उपयोग।\n2. पानी के साथ घुलनशील खाद देकर उर्वरक लागत में 25-30% की कमी।\n3. असिंचित व सूखे क्षेत्रों में फसलों को सुरक्षित सिंचाई उपलब्ध कराना।\n4. भूजल स्तर को गिरने से रोकना।",
        
        "eligibility_en": "• Farmer must own cultivable agricultural land.\n• Must have an assured source of water (tubewell, open well, farm pond, or canal access) and operational pump set.\n• Maximum assistance limit is 5 hectares per farmer/beneficiary.\n• Must not have availed government subsidy on micro-irrigation for the same land parcel in the preceding 7 years.",
        "eligibility_hi": "• किसान के पास अपनी कृषि भूमि का मालिकाना हक होना चाहिए।\n• खेत पर सुनिश्चित पानी का स्रोत (ट्यूबवेल, कुआं, खेत तालाब) एवं विद्युत/डीजल पंपसेट उपलब्ध होना चाहिए।\n• एक किसान को अधिकतम 5 हेक्टेयर क्षेत्र तक सब्सिडी देय है।\n• उसी खसरे पर पिछले 7 वर्षों में ड्रिप/स्प्रिंकलर की सब्सिडी न ली गई हो।",
        
        "benefits_en": "• Small and Marginal Farmers (up to 2 hectares): 55% subsidy on indicative system cost.\n• Other Farmers (above 2 hectares): 45% subsidy on indicative system cost.\n• Water savings of 40% to 50% compared to flood irrigation.\n• Yield increase of 20% to 40% due to uniform root hydration and fertigation.",
        "benefits_hi": "• छोटे व सीमांत किसान (2 हेक्टेयर तक): उपकरण लागत पर 55% सरकारी अनुदान।\n• बड़े किसान (2 हेक्टेयर से अधिक): उपकरण लागत पर 45% सरकारी अनुदान।\n• पारंपरिक सिंचाई की तुलना में 40% से 50% पानी की बचत।\n• पैदावार में 25% से 40% की बढ़ोत्तरी और बिजली बिल में कमी।",
        
        "documents_en": "1. Aadhaar Card\n2. Land Revenue Record (Khasra, Khatauni / Jamabandi / 7/12 extract)\n3. Water Source Certificate / Electricity bill of pump set\n4. Bank Passbook copy (Aadhaar linked)\n5. Caste Certificate (for SC/ST category to avail top-up subsidy)\n6. Soil & Water test report (where applicable)",
        "documents_hi": "1. आधार कार्ड\n2. भू-अभिलेख (खसरा, खतौनी नकल)\n3. जल स्रोत व बिजली कनेक्शन का बिल या प्रमाण पत्र\n4. आधार लिंक बैंक पासबुक की प्रति\n5. जाति प्रमाण पत्र (एससी/एसटी किसानों को अतिरिक्त छूट हेतु)\n6. खेत का नक्शा",
        
        "how_to_apply_en": "Process is decentralized via State Agriculture/Horticulture DBT Portals:\n1. Visit your state's portal (e.g., MP dbt.mpdage.org, UP upagriculture.com, Maharashtra mahadbt.maharashtra.gov.in, Rajasthan rajkisan.rajasthan.gov.in).\n2. Register with Aadhaar e-KYC and select 'Micro Irrigation / PMKSY'.\n3. Choose drip or sprinkler system type and select an authorized empanelled manufacturer.\n4. Upload land records and water proof.\n5. Field verification is conducted by local Horticulture/Agri officer.\n6. After pre-sanction, vendor installs the system, and subsidy is transferred directly via DBT.",
        "how_to_apply_hi": "आवेदन राज्य के कृषि/उद्यानिकी डीबीटी पोर्टल के माध्यम से होता है:\n1. अपने राज्य के पोर्टल (जैसे म.प्र. dbt.mpdage.org, राजस्थान rajkisan.rajasthan.gov.in, उप्र upagriculture.com) पर जाएं।\n2. आधार नंबर से ई-केवाईसी कर 'सूक्ष्म सिंचाई (ड्रिप/स्प्रिंकलर)' योजना चुनें।\n3. अधिकृत कंपनी/वेंडर का चयन करें और जमीन के कागजात अपलोड करें।\n4. कृषि/उद्यानिकी अधिकारी द्वारा खेत का भौतिक सत्यापन (Pre-inspection) किया जाएगा।\n5. स्वीकृति मिलने पर उपकरण स्थापित होगा और अनुदान सीधे आपके बैंक खाते में जमा होगा।",
        
        "official_website": "https://pmksy.gov.in",
        
        "status_check_en": "Login to your respective State Agriculture DBT Portal using Application ID or Aadhaar Number > Click 'Track Application Status'.",
        "status_check_hi": "अपने राज्य के कृषि डीबीटी पोर्टल पर आवेदन संख्या या आधार नंबर डालकर 'आवेदन की स्थिति' जांचें।",
        
        "conditions_en": "Important Rules:\n• Only BIS-certified equipment purchased from empanelled authorized manufacturers is eligible for subsidy.\n• Lock-in Period: Beneficiary cannot claim subsidy again for the same piece of land for 7 years (the expected life of the micro-irrigation system).",
        "conditions_hi": "महत्वपूर्ण नियम एवं शर्तें:\n• केवल अधिकृत सूचीबद्ध निर्माताओं से खरीदे गए बीआईएस (BIS) प्रमाणित ड्रिप/स्प्रिंकलर उपकरण ही अनुदान हेतु पात्र हैं।\n• लॉक-इन अवधि: किसान उसी भूमि के टुकड़े पर अगले 7 वर्षों तक पुनः अनुदान का दावा नहीं कर सकता।"
    },

    {
        "id": "shc",
        "name_en": "Soil Health Card Scheme",
        "name_hi": "मृदा स्वास्थ्य कार्ड योजना (Soil Health Card)",
        "icon": "🧪",
        "status": "Active",
        "status_hi": "सक्रिय (Active)",
        "last_verified": "November 2026",
        "category": "Soil Testing & Fertility",
        "short_desc_en": "Provides free soil testing and a customized health report card containing 12 nutrient parameters and exact fertilizer recommendations for crops.",
        "short_desc_hi": "खेत की मिट्टी की 12 पोषक तत्वों पर निशुल्क वैज्ञानिक जांच और फसलों के लिए खाद-उर्वरक की सटीक सिफारिश पत्र।",
        "eligibility_summary_en": "All farmers holding agricultural land across every State and Union Territory in India.",
        "eligibility_summary_hi": "भारत के सभी राज्यों के सभी किसान जिनके पास खेती योग्य जमीन है।",
        "main_benefits_en": "Free scientific soil testing report issued every 3 years; reduces chemical fertilizer costs by 15-20% and prevents soil degradation.",
        "main_benefits_hi": "प्रत्येक 3 वर्ष में निशुल्क मृदा स्वास्थ्य रिपोर्ट। रासायनिक खाद की लागत में 15-20% की कमी व मिट्टी की उर्वरा शक्ति में सुधार।",
        
        "overview_en": "Launched in February 2015 by the Government of India, the scheme provides Soil Health Cards to all farmers containing status of their soil in respect of 12 parameters (N, P, K, S, Zn, Fe, Cu, Mn, Bo, pH, EC, OC) and crop-wise dosage recommendations.",
        "overview_hi": "फरवरी 2015 में शुरू की गई यह योजना किसानों को उनके खेत की मिट्टी की वैज्ञानिक जांच रिपोर्ट (मृदा स्वास्थ्य कार्ड) देती है, जिसमें 12 आवश्यक पोषक तत्वों की स्थिति और संतुलित खाद की मात्रा दर्ज होती है।",
        
        "objectives_en": "1. Assess soil nutrient status and issue cards to farmers on a recurring 3-year cycle.\n2. Promote balanced use of fertilizers (Urea, DAP, Potash) based on actual soil deficiency.\n3. Enhance farm yield while preserving long-term soil microbial biodiversity and organic carbon.",
        "objectives_hi": "1. मिट्टी के स्वास्थ्य की जांच कर हर 3 साल में किसानों को रिपोर्ट देना।\n2. यूरिया और डीएपी के अत्यधिक प्रयोग को रोककर संतुलित खाद उपयोग को बढ़ावा देना।\n3. फसल उत्पादकता में सुधार और जैविक कार्बन (Organic Carbon) को बढ़ाना।",
        
        "eligibility_en": "• All farmers owning agricultural land in India.\n• Applicable to both irrigated and rainfed farming systems.",
        "eligibility_hi": "• देश का कोई भी किसान जिसके पास अपनी कृषि भूमि है।\n• सिंचित और असिंचित दोनों प्रकार के खेतों के लिए लागू।",
        
        "benefits_en": "• Complete laboratory testing of 12 parameters:\n  - Macro-nutrients: Nitrogen (N), Phosphorus (P), Potassium (K)\n  - Secondary nutrient: Sulphur (S)\n  - Micronutrients: Zinc (Zn), Iron (Fe), Copper (Cu), Manganese (Mn), Boron (Bo)\n  - Physical parameters: pH (Acidity/Alkalinity), EC (Electrical Conductivity), OC (Organic Carbon)\n• Customized fertilizer dosage chart for selected crops (e.g., Wheat, Soybean, Mustard).\n• Reduces fertilizer input costs by 15% to 20% by cutting unnecessary urea/DAP use.",
        "benefits_hi": "• मिट्टी के 12 मुख्य घटकों की निशुल्क जांच (नाइट्रोजन, फास्फोरस, पोटाश, सल्फर, जिंक, आयरन, कॉपर, मैंगनीज, बोरॉन, पीएच, लवणता, जैविक कार्बन)।\n• फसलवार खाद की सटीक मात्रा (जैसे गेहूं के लिए कितने बैग यूरिया/डीएपी चाहिए)।\n• अनावश्यक खाद के खर्च में 15 से 20% की बचत।",
        
        "documents_en": "1. Aadhaar Card\n2. Khasra / Survey Number of field\n3. Mobile number\n4. Details of previous crops and intended upcoming crop",
        "documents_hi": "1. आधार कार्ड\n2. खेत का खसरा नंबर / खाता संख्या\n3. मोबाइल नंबर\n4. पिछली फसल और अगली बोई जाने वाली फसल का विवरण",
        
        "how_to_apply_en": "Offline / Institutional Process:\n1. Agriculture department field staff or local Krishi Vigyan Kendra (KVK) collects GPS-tagged soil samples from farmer fields in a grid pattern (2.5 ha for irrigated, 10 ha for rainfed).\n2. Farmers can also directly collect a 500g composite soil sample following V-shape digging and submit it to the nearest Soil Testing Laboratory (STL) or Block Agriculture Office.\n\nOnline Access:\nVisit soilhealth.dac.gov.in > Farmers can download their existing Soil Health Card by entering State, District, Sub-District, and Village.",
        "how_to_apply_hi": "प्रक्रिया:\n1. कृषि विभाग के ग्राम सेवक या कृषि विज्ञान केंद्र (KVK) द्वारा खेत से मिट्टी का नमूना लिया जाता है।\n2. किसान स्वयं भी अपने खेत के 4-5 स्थानों से V-आकार में 15 सेमी गहरा गड्ढा खोदकर आधा किलो मिट्टी नजदीकी मिट्टी परीक्षण प्रयोगशाला (STL) में जमा कर सकते हैं।\n3. परीक्षण के उपरांत मृदा स्वास्थ्य कार्ड जारी होता है।\n4. पोर्टल soilhealth.dac.gov.in से किसान अपना कार्ड ऑनलाइन भी डाउनलोड कर सकते हैं।",
        
        "official_website": "https://soilhealth.dac.gov.in",
        
        "status_check_en": "Visit soilhealth.dac.gov.in > Click 'Print Soil Health Card' > Select State, District, Sub-District, Village > Search by Farmer Name or Khasra No.",
        "status_check_hi": "soilhealth.dac.gov.in पर जाएं > 'Print Soil Health Card' पर क्लिक करें > अपना राज्य, जिला, ब्लॉक और गांव चुनकर नाम या खसरा नंबर से कार्ड खोजें व प्रिंट करें।",
        
        "conditions_en": "Important Rules:\n• Soil sample must not be collected immediately after fertilizer application or irrigation.\n• Soil Health Card is valid for a period of 3 years, after which re-testing is recommended.",
        "conditions_hi": "महत्वपूर्ण नियम एवं शर्तें:\n• रासायनिक खाद डालने या सिंचाई के तुरंत बाद मिट्टी का नमूना नहीं लेना चाहिए।\n• मृदा स्वास्थ्य कार्ड (Soil Health Card) 3 वर्ष की अवधि के लिए वैध रहता है, जिसके बाद पुनः परीक्षण की सिफारिश की जाती है।"
    },

    {
        "id": "pmkmy",
        "name_en": "Pradhan Mantri Kisan Maandhan Yojana (PM-KMY)",
        "name_hi": "प्रधानमंत्री किसान मानधन योजना (PM-KMY - किसान पेंशन)",
        "icon": "👴",
        "status": "Active",
        "status_hi": "सक्रिय (Active)",
        "last_verified": "November 2026",
        "category": "Old Age Social Security & Pension",
        "short_desc_en": "A voluntary and contributory old-age pension scheme providing an assured monthly pension of ₹3,000 to small and marginal farmers upon attaining 60 years of age.",
        "short_desc_hi": "छोटे और सीमांत किसानों के लिए 60 वर्ष की आयु के बाद ₹3,000 प्रति माह की सुनिश्चित जीवन भर सामाजिक सुरक्षा पेंशन।",
        "eligibility_summary_en": "Small & Marginal Farmers owning up to 2 hectares cultivable land, entry age 18 to 40 years.",
        "eligibility_summary_hi": "2 हेक्टेयर (5 एकड़) तक जमीन वाले छोटे/सीमांत किसान जिनकी आयु 18 से 40 वर्ष के बीच हो।",
        "main_benefits_en": "Assured pension of ₹3,000/month after age 60; Central Government contributes a 50% equal matching contribution alongside the farmer's monthly ₹55-₹200 contribution.",
        "main_benefits_hi": "60 वर्ष के बाद ₹3,000 मासिक पेंशन। किसान के मासिक अंशदान (₹55 से ₹200) के बराबर 50% अंशदान केंद्र सरकार देती है।",
        
        "overview_en": "PM-KMY is a Central Sector pension scheme managed by the Life Insurance Corporation of India (LIC) and Department of Agriculture & Farmers Welfare, securing the livelihood of aging farmers who lack social security nets.",
        "overview_hi": "भारतीय जीवन बीमा निगम (LIC) द्वारा संचालित यह योजना बुढ़ापे में किसानों को आर्थिक सुरक्षा देने हेतु शुरू की गई है, ताकि 60 वर्ष की आयु के बाद उन्हें नियमित मासिक आय मिलती रहे।",
        
        "objectives_en": "1. Provide comprehensive social security and dignity of life to small and marginal farmers in their old age.\n2. Ensure old-age livelihood protection through an institutional pension mechanism.\n3. Encourage voluntary savings with equal matching support from the Government of India.",
        "objectives_hi": "1. वृद्धावस्था में लघु एवं सीमांत किसानों को आर्थिक आत्मनिर्भरता व सम्मानजनक जीवन देना।\n2. बुढ़ापे में दवा, भोजन और बुनियादी जरूरतों के लिए दूसरों पर निर्भरता खत्म करना।\n3. भारत सरकार द्वारा समान 50% अंशदान देकर किसानों को बचत के लिए प्रेरित करना।",
        
        "eligibility_en": "• Must be a Small or Marginal Farmer (SMF) with cultivable landholding of up to 2 hectares (5 acres) in State land records.\n• Entry Age between 18 and 40 years.\n• Must not be covered under other statutory social security schemes like NPS, EPFO, ESIC, PM-SYM, or PM-LVM.\n• Must not be an Income Tax payer.",
        "eligibility_hi": "• राज्य भू-अभिलेख के अनुसार 2 हेक्टेयर (लगभग 5 एकड़) तक कृषि योग्य भूमि वाले किसान।\n• प्रवेश आयु: 18 से 40 वर्ष के मध्य।\n• किसी अन्य पेंशन योजना (NPS, EPFO, ESIC, श्रम योगी मानधन) का लाभार्थी नहीं होना चाहिए।\n• आयकरदाता (Income Tax Payer) नहीं होना चाहिए।",
        
        "benefits_en": "• Fixed monthly pension of ₹3,000 credited to the beneficiary's bank account upon reaching 60 years of age.\n• Equal matching contribution: Farmer contributes ₹55 to ₹200 per month (depending on entry age), and the Central Government deposits the exact same matching amount into the pension fund.\n• Family Pension: In case of death of the pensioner, the spouse receives 50% of the pension (₹1,500/month) as family pension.\n• Option to auto-debit the monthly contribution directly from PM-KISAN quarterly installments.",
        "benefits_hi": "• 60 वर्ष की आयु पूरी होने पर ₹3,000 की सुनिश्चित मासिक पेंशन आजीवन।\n• किसान जितनी राशि जमा करेगा (उम्र के अनुसार ₹55 से ₹200 प्रतिमाह), उतनी ही बराबर राशि सरकार जमा करती है।\n• किसान चाहे तो इस राशि को अपनी पीएम-किसान (PM-KISAN) की ₹2,000 की किस्त से स्वतः कटवा सकता है।\n• किसान की मृत्यु पर पति/पत्नी को 50% पारिवारिक पेंशन (₹1,500 प्रति माह) आजीवन मिलती है।",
        
        "documents_en": "1. Aadhaar Card\n2. Savings Bank Account Passbook / IFSC (Aadhaar linked)\n3. Land ownership document (Khasra / Khatauni copy)\n4. Mobile number for OTP registration",
        "documents_hi": "1. आधार कार्ड\n2. बैंक पासबुक (आईएफएससी कोड सहित)\n3. जमीन की खतौनी / खसरा नकल\n4. सक्रिय मोबाइल नंबर",
        
        "how_to_apply_en": "Online Process:\n1. Visit maandhan.in or pmkmy.gov.in > Select 'Self Enrollment'.\n2. Enter mobile number, verify OTP, and enter Aadhaar details.\n3. System automatically calculates monthly contribution based on age.\n4. Setup Bank auto-debit mandate and generate Kisan Pension Card.\n\nOffline Process:\nVisit nearest Common Service Centre (CSC) with Aadhaar, bank passbook, and land papers. VLE will complete biometrics and issue the laminated Pension Card on the spot.",
        "how_to_apply_hi": "ऑनलाइन प्रक्रिया:\n1. पोर्टल maandhan.in पर जाएं और 'Self Enrollment' चुनें।\n2. मोबाइल नंबर और ओटीपी से लॉगिन कर आधार विवरण भरें।\n3. उम्र के अनुसार मासिक अंशदान की पर्ची बनेगी और किसान पेंशन कार्ड डाउनलोड होगा।\n\nऑफलाइन प्रक्रिया:\nनजदीकी सीएससी (CSC) केंद्र पर आधार कार्ड और बैंक पासबुक लेकर जाएं। वीएलई बायोमेट्रिक सत्यापन कर तुरंत 'किसान पेंशन कार्ड' जारी करेगा।",
        
        "official_website": "https://maandhan.in",
        
        "status_check_en": "Visit maandhan.in > Login with Pension Card Number or Registered Mobile Number > View contribution ledger and account status.",
        "status_check_hi": "maandhan.in पर जाकर अपने पेंशन कार्ड नंबर या मोबाइल नंबर से लॉगिन कर जमा किस्तों का विवरण देखें।",
        
        "conditions_en": "Important Rules:\n• Exit Policy: If a subscriber exits within 10 years, only their own contribution is refunded with savings bank interest rate. If exited after 10 years, refunded with fund interest rate.\n• Institutional landholders, constitutional post holders, and government employees are excluded.",
        "conditions_hi": "महत्वपूर्ण नियम एवं शर्तें:\n• निकास नीति: यदि किसान 10 वर्ष से पूर्व योजना छोड़ता है तो केवल उसका अंशदान बचत बैंक ब्याज सहित वापस मिलेगा। 10 वर्ष बाद फंड की ब्याज दर पर भुगतान होगा।\n• संस्थागत भूमिधारक, संवैधानिक पदधारक और सरकारी पेंशनभोगी अपात्र हैं।"
    },

    {
        "id": "aif",
        "name_en": "Agriculture Infrastructure Fund (AIF)",
        "name_hi": "कृषि अवसंरचना कोष (Agriculture Infrastructure Fund - AIF)",
        "icon": "🏭",
        "status": "Active",
        "status_hi": "सक्रिय (Active)",
        "last_verified": "November 2026",
        "category": "Post-Harvest Infrastructure & Loans",
        "short_desc_en": "Provides medium-to-long term debt financing with a 3% interest subvention for establishing post-harvest facilities, warehouses, cold storages, and farm equipment hubs.",
        "short_desc_hi": "गोदाम, कोल्ड स्टोरेज, सॉर्टिंग-ग्रेडिंग यूनिट व कृषि मशीनरी बैंक लगाने हेतु 3% ब्याज छूट पर ₹2 करोड़ तक का बैंक ऋण।",
        "eligibility_summary_en": "Farmers, Agri-entrepreneurs, Start-ups, FPOs, PACS, SHGs, and Cooperatives establishing agricultural post-harvest infrastructure.",
        "eligibility_summary_hi": "किसान, कृषि उद्यमी, स्टार्टअप, एफपीओ (FPO), पैक्स (PACS) एवं स्वयं सहायता समूह।",
        "main_benefits_en": "3% per annum interest subvention on loans up to ₹2 Crore for up to 7 years; Credit guarantee coverage under CGTMSE paid by Government.",
        "main_benefits_hi": "₹2 करोड़ तक के ऋण पर 7 वर्षों के लिए 3% वार्षिक ब्याज छूट। बिना अतिरिक्त गारंटी के सीजीटीएमएसई (CGTMSE) क्रेडिट सुरक्षा।",
        
        "overview_en": "AIF is a ₹1 Lakh Crore pan-India financing facility launched in 2020 by the Ministry of Agriculture to build post-harvest management infrastructure and community farming assets, reducing post-harvest losses and enabling farmers to fetch higher value.",
        "overview_hi": "वर्ष 2020 में ₹1 लाख करोड़ के बजट के साथ शुरू की गई यह योजना खेत के पास आधुनिक गोदाम, कोल्ड स्टोरेज, प्रसंस्करण केंद्र और कस्टम हायरिंग केंद्र बनाने हेतु भारी ब्याज छूट पर ऋण उपलब्ध कराती है।",
        
        "objectives_en": "1. Mobilize medium-to-long term debt financing for viable post-harvest management infrastructure.\n2. Curtail post-harvest crop wastage (currently 15-20% in horticulture and grains).\n3. Empower farmers and FPOs to store produce and sell when market rates are peak rather than distress-selling at harvest.",
        "objectives_hi": "1. फसल कटाई के बाद होने वाले नुकसान को कम करना।\n2. खेत के नजदीक आधुनिक भंडारण व कोल्ड स्टोरेज की स्थापना।\n3. किसानों व एफपीओ को कटाई के तुरंत बाद औने-पौने दाम पर फसल बेचने (Distress Sale) से बचाना।",
        
        "eligibility_en": "• Individual Farmers and Groups of Farmers.\n• Primary Agricultural Credit Societies (PACS) and Marketing Cooperative Societies.\n• Farmer Producer Organizations (FPOs).\n• Self Help Groups (SHGs) and Joint Liability Groups (JLGs).\n• Agri-entrepreneurs and Agricultural Start-ups.\n• Agricultural Produce Market Committees (APMCs).",
        "eligibility_hi": "• व्यक्तिगत किसान और किसान समूह।\n• प्राथमिक कृषि साख समितियां (PACS) एवं सहकारी समितियां।\n• किसान उत्पादक संगठन (FPO)।\n• कृषि उद्यमी, ग्रामीण युवा और एग्री-स्टार्टअप।\n• स्वयं सहायता समूह (SHG)।",
        
        "benefits_en": "• Interest Subvention: 3% per annum subvention on loans up to ₹2 Crore for a maximum duration of 7 years.\n• Credit Guarantee: Credit guarantee fee for loans up to ₹2 Crore covered under CGTMSE (Credit Guarantee Fund Trust for Micro and Small Enterprises).\n• Multiple Projects: An entity can setup multiple projects in different locations (up to 25 projects).\n• Convergence: Can be merged with capital subsidy schemes like SMAM, PMFME, and MIDH.",
        "benefits_hi": "• ₹2 करोड़ तक के बैंक ऋण पर 7 साल तक 3% की वार्षिक ब्याज छूट (जैसे 9% ब्याज वाला ऋण केवल 6% पर मिलता है)।\n• ₹2 करोड़ तक के लोन की गारंटी सरकार (CGTMSE) देती है, अलग से भारी जमीन बंधक की अनिवार्यता नहीं।\n• केंद्र व राज्य की अन्य सब्सिडी योजनाओं (जैसे फूड प्रोसेसिंग, सोलर पंप) के साथ जोड़कर लाभ लिया जा सकता है।",
        
        "documents_en": "1. Detailed Project Report (DPR) / Business Plan\n2. Applicant identity and address proof (Aadhaar / PAN)\n3. Land ownership / long-term registered lease deed (minimum 10 years)\n4. Bank account statement of last 6 months\n5. Quotations and estimates of machinery/construction from authorized vendors",
        "documents_hi": "1. प्रोजेक्ट रिपोर्ट (DPR - Detailed Project Report)\n2. आवेदक का आधार कार्ड व पैन कार्ड\n3. जमीन के मालिकाना हक या 10 वर्षीय रजिस्टर्ड लीज के कागजात\n4. पिछले 6 महीने का बैंक स्टेटमेंट\n5. मशीनरी और निर्माण कार्य के अधिकृत कोटेशन",
        
        "how_to_apply_en": "Online Process:\n1. Visit the dedicated AIF portal: agriinfra.dac.gov.in.\n2. Register as a 'Beneficiary' using Aadhaar and mobile OTP.\n3. Fill online loan application, choose project type (Warehouse, Silo, Cold chain, Sorting unit), and enter bank preference.\n4. Upload Project Report (DPR) and land documents.\n5. Project is appraised online by Ministry PMU and routed to your chosen bank.\n6. Bank sanctions loan, and interest subvention is automatically routed via the portal.",
        "how_to_apply_hi": "ऑनलाइन प्रक्रिया:\n1. आधिकारिक पोर्टल agriinfra.dac.gov.in पर जाएं।\n2. 'Beneficiary Registration' पर क्लिक कर आधार व मोबाइल से खाता बनाएं।\n3. प्रोजेक्ट का प्रकार चुनें (गोदाम, कोल्ड स्टोर, ग्रेडिंग यूनिट, कस्टम हायरिंग) और पसंदीदा बैंक चुनें।\n4. अपनी प्रोजेक्ट रिपोर्ट (DPR) और जमीन के कागजात अपलोड करें।\n5. मंत्रालय द्वारा ऑनलाइन समीक्षा के बाद आवेदन सीधे बैंक को भेजा जाता है, जहां से ऋण स्वीकृत होता है।",
        
        "official_website": "https://agriinfra.dac.gov.in",
        
        "status_check_en": "Login to agriinfra.dac.gov.in using your Beneficiary Login credentials > Check status under 'Application Tracking' dashboard.",
        "status_check_hi": "agriinfra.dac.gov.in पर लॉगिन करें और 'Application Tracking' में जाकर बैंक मंजूरी और ब्याज छूट की स्थिति देखें।",
        
        "conditions_en": "Important Rules:\n• Minimum promoter contribution is 10% of total project cost.\n• If loan exceeds ₹2 Crore, interest subvention of 3% is restricted strictly to the first ₹2 Crore.",
        "conditions_hi": "महत्वपूर्ण नियम एवं शर्तें:\n• कुल परियोजना लागत में कम से कम 10% प्रमोटर अंशदान अनिवार्य है।\n• यदि ऋण ₹2 करोड़ से अधिक है, तो 3% की ब्याज छूट केवल पहले ₹2 करोड़ तक ही सीमित रहेगी।"
    },

    {
        "id": "nmnf",
        "name_en": "National Mission on Natural Farming (NMNF / Bhartiya Prakritik Krishi)",
        "name_hi": "राष्ट्रीय प्राकृतिक खेती मिशन (NMNF / प्राकृतिक कृषि)",
        "icon": "🌱",
        "status": "Active",
        "status_hi": "सक्रिय (Active)",
        "last_verified": "November 2026",
        "category": "Organic & Natural Farming",
        "short_desc_en": "Promotes chemical-free, natural farming based on indigenous cow dung and urine formulations (Jeevamrit, Beejamrit) with adoption incentives and free certification.",
        "short_desc_hi": "रसायन मुक्त, देसी गाय आधारित प्राकृतिक खेती (जीवामृत, बीजामृत) को बढ़ावा देने हेतु ₹4,000/एकड़ प्रोत्साहन राशि व निशुल्क प्रमाणीकरण।",
        "eligibility_summary_en": "Farmers willing to switch completely from chemical inputs to natural farming, prioritizing farmers with indigenous (Desi) cows.",
        "eligibility_summary_hi": "रासायनिक खाद व कीटनाशक त्यागकर प्राकृतिक खेती अपनाने वाले किसान। देसी गाय पालने वाले किसानों को प्राथमिकता।",
        "main_benefits_en": "Financial incentive of up to ₹4,000 per acre for transition period, support for establishing Bio-Input Resource Centres (BRCs), and free portal certification.",
        "main_benefits_hi": "प्राकृतिक खेती अपनाने पर प्रोत्साहन राशि, गांव में बायो-इनपुट रिसोर्स सेंटर (BRC) की स्थापना, और राष्ट्रीय लोगो के साथ फ्री सर्टिफिकेशन।",
        
        "overview_en": "NMNF is a flagship scheme by the Department of Agriculture to scale up non-chemical, ecological farming practices rooted in Indian traditional agricultural wisdom (such as Subhash Palekar Natural Farming).",
        "overview_hi": "यह केंद्र सरकार का एक प्रमुख मिशन है जो रासायनिक खादों और विषैले कीटनाशकों के स्थान पर देसी गाय के गोबर-गोमूत्र, नीम और वानस्पतिक काढ़े पर आधारित टिकाऊ खेती को प्रोत्साहित करता है।",
        
        "objectives_en": "1. Eliminate reliance on synthetic chemical fertilizers and poisonous pesticides.\n2. Lower cultivation costs to make farming remunerative for smallholders.\n3. Restore natural soil microbial biology, earthworm activity, and carbon sequestration.\n4. Provide consumers with healthy, residue-free nutritious food.",
        "objectives_hi": "1. खेती को पूरी तरह जहरमुक्त और रसायनमुक्त बनाना।\n2. बाहर से खाद-कीटनाशक खरीदने का खर्च शून्य कर खेती की लागत घटाना।\n3. मिट्टी में केंचुओं और मित्र जीवाणुओं की संख्या बढ़ाकर जमीन की उपजाऊ शक्ति लौटाना।\n4. उपभोक्ताओं को विषमुक्त और पौष्टिक खाद्यान्न उपलब्ध कराना।",
        
        "eligibility_en": "• Any farmer willing to commit to 100% chemical-free natural farming on contiguous land.\n• Farmers owning local indigenous cattle (Desi Cow) are given top priority.\n• Implemented in village clusters of 50 hectares (organized through Gram Panchayats or FPOs).\n• Must register on the National Natural Farming Portal.",
        "eligibility_hi": "• रासायनिक खाद और खरपतवारनाशक का उपयोग पूरी तरह बंद करने का संकल्प लेने वाले किसान।\n• देसी नस्ल की गाय रखने वाले किसानों को विशेष वरीयता।\n• 50 हेक्टेयर के ग्राम पंचायत स्तरीय क्लस्टर में समूह बनाकर आवेदन।\n• राष्ट्रीय प्राकृतिक खेती पोर्टल पर पंजीकरण अनिवार्य।",
        
        "benefits_en": "• Adoption incentive of ₹4,000 to ₹12,000 per hectare disbursed over transition phases.\n• Hands-on field training and handholding by certified Master Trainers (Krishi Sakhis / CRPs).\n• Setup of 10,000 village-level Bio-Input Resource Centres (BRCs) providing ready Jeevamrit, Beejamrit, and Neemastra.\n• Simple, farmer-friendly digital certification and National Natural Farming branding for premium market pricing.",
        "benefits_hi": "• प्राकृतिक खेती अपनाने वाले किसानों को रूपांतरण चरण में ₹4,000/एकड़ तक की सीधी प्रोत्साहन राशि (DBT)।\n• कृषि सखी और मास्टर ट्रेनर द्वारा खेत पर जाकर जीवामृत और घनजीवामृत बनाने का निशुल्क प्रशिक्षण।\n• स्थानीय स्तर पर बायो-इनपुट रिसोर्स सेंटर (BRC) की स्थापना।\n• प्राकृतिक उत्पाद हेतु राष्ट्रीय लोगो (National Logo) और निशुल्क प्रमाण-पत्र जिससे बाजार में फसल का अधिक भाव मिले।",
        
        "documents_en": "1. Aadhaar Card\n2. Land Records (Khasra / Khatauni)\n3. Bank Account details (Aadhaar linked)\n4. Livestock / Indigenous cow declaration (if available)\n5. Undertaking declaring non-use of synthetic chemical fertilizers",
        "documents_hi": "1. आधार कार्ड\n2. जमीन के कागजात (खसरा/खतौनी)\n3. बैंक पासबुक की प्रति\n4. देसी गाय के स्वामित्व का घोषणा पत्र (यदि उपलब्ध हो)\n5. रासायनिक खाद व कीटनाशक का प्रयोग न करने का शपथ-पत्र",
        
        "how_to_apply_en": "Online Process:\n1. Visit the official National Mission on Natural Farming portal: naturalfarming.dac.gov.in.\n2. Register as a farmer by providing Aadhaar and basic farm details.\n3. Select your village cluster and submit.\n\nOffline Process:\nContact your local Gram Sevak, Block Agriculture Officer, or nearest Krishi Vigyan Kendra (KVK) to enroll in your village's Natural Farming cluster.",
        "how_to_apply_hi": "ऑनलाइन प्रक्रिया:\n1. आधिकारिक पोर्टल naturalfarming.dac.gov.in पर जाएं।\n2. 'Farmer Registration' पर क्लिक कर आधार नंबर और खेत का रकबा दर्ज करें।\n3. अपने गांव के क्लस्टर का चयन कर सबमिट करें।\n\nऑफलाइन प्रक्रिया:\nनजदीकी कृषि विज्ञान केंद्र (KVK), ग्राम सेवक या ब्लॉक कृषि अधिकारी से संपर्क कर अपने गांव के प्राकृतिक खेती समूह में नाम दर्ज कराएं।",
        
        "official_website": "https://naturalfarming.dac.gov.in",
        
        "status_check_en": "Login to naturalfarming.dac.gov.in using mobile OTP to track your cluster onboarding and certificate status.",
        "status_check_hi": "naturalfarming.dac.gov.in पर मोबाइल नंबर से लॉगिन कर क्लस्टर में अपने सत्यापन व प्रमाण पत्र की स्थिति देखें।",
        
        "conditions_en": "Important Rules:\n• Total prohibition on synthetic chemical fertilizers, synthetic insecticides, and GMO seeds.\n• Transition to natural soil biology takes 2-3 seasons; farmers are advised to begin with a portion of their land.",
        "conditions_hi": "महत्वपूर्ण नियम एवं शर्तें:\n• सिंथेटिक रासायनिक उर्वरक, कीटनाशक और जीएमओ (GMO) बीजों का उपयोग पूर्णतः प्रतिबंधित है।\n• प्राकृतिक खेती में मिट्टी की उत्पादकता बनने में 2-3 मौसम लगते हैं, इसलिए शुरुआत में खेत के एक हिस्से से शुरू करने की सलाह दी जाती है।"
    },

    {
        "id": "pm_kusum",
        "name_en": "PM-KUSUM (Solar Agricultural Pumps & Solarization)",
        "name_hi": "पीएम-कुसुम योजना (सोलर कृषि पंप एवं सोलराइजेशन)",
        "icon": "☀️",
        "status": "Active",
        "status_hi": "सक्रिय (Active)",
        "last_verified": "November 2026",
        "category": "Solar Energy & Irrigation",
        "short_desc_en": "Provides up to 60% combined government subsidies (30% Central + 30% State) for installing standalone solar irrigation pumps and solarizing grid-connected pumps.",
        "short_desc_hi": "खेत में सोलर पंप (3 HP से 7.5 HP) लगाने हेतु 60% सरकारी अनुदान (30% केंद्र + 30% राज्य) तथा अतिरिक्त बिजली बेचकर कमाई का अवसर।",
        "eligibility_summary_en": "Farmers, groups of farmers, and cooperatives with agricultural land lacking reliable daytime electricity or seeking diesel replacement.",
        "eligibility_summary_hi": "सभी किसान जिनके पास कृषि योग्य भूमि व पानी का स्रोत है और वे डीजल पंप या बिजली की कमी से परेशान हैं।",
        "main_benefits_en": "60% subsidy on solar pump benchmark cost; farmer pays only 10-40% balance (bank loan available for up to 30%). Free daytime solar irrigation for 25 years.",
        "main_benefits_hi": "सोलर पंप की लागत पर 60% भारी सब्सिडी। किसान का हिस्सा केवल 10% से 40% (बैंक ऋण उपलब्ध)। 25 वर्षों तक दिन में मुफ्त बिजली।",
        
        "overview_en": "Launched by the Ministry of New and Renewable Energy (MNRE), PM-KUSUM de-dieselizes irrigation, provides daytime power reliability to farmers, and allows selling surplus solar energy to the local DISCOM grid.",
        "overview_hi": "नवीन और नवीकरणीय ऊर्जा मंत्रालय (MNRE) द्वारा शुरू की गई यह योजना किसानों को महंगे डीजल और रात की बिजली से मुक्ति दिलाकर खेत पर सोलर पंप लगाने हेतु 60% तक सब्सिडी देती है।",
        
        "objectives_en": "1. Eliminate recurring diesel fuel costs for off-grid irrigation pumps.\n2. Provide reliable, free daytime electricity for irrigation.\n3. Turn farmers into 'Urjadata' (energy producers) by selling surplus solar power back to the electricity grid.\n4. Mitigate carbon emissions and foster clean green agriculture.",
        "objectives_hi": "1. सिंचाई में महंगे डीजल का खर्च पूरी तरह समाप्त करना।\n2. किसानों को रात में सिंचाई करने की परेशानी से बचाकर दिन में निर्बाध सौर ऊर्जा देना।\n3. अतिरिक्त बिजली ग्रिड को बेचकर किसानों की अतिरिक्त नियमित आय सुनिश्चित करना।",
        
        "eligibility_en": "• Individual farmers, groups of farmers, Water User Associations, and FPOs.\n• Must own cultivable land with an existing functional borewell, tubewell, or open well.\n• Component B: For areas without regular electric grid connection.\n• Component C: For farmers already having an active grid-connected electric pump connection.",
        "eligibility_hi": "• व्यक्तिगत किसान, किसान समूह और जल उपभोक्ता संस्थाएं।\n• खेत में जल स्रोत (बोरवेल, कुआं, तालाब) उपलब्ध होना अनिवार्य।\n• घटक-बी: उन किसानों के लिए जहां बिजली ग्रिड नहीं है और वे डीजल पंप पर निर्भर हैं।\n• घटक-सी: उन किसानों के लिए जिनके पास पहले से बिजली कनेक्शन वाला पंप है और वे उसे सोलर करना चाहते हैं।",
        
        "benefits_en": "• Central Financial Assistance (CFA): 30% of benchmark cost.\n• State Government Subsidy: 30% of benchmark cost.\n• Farmer Contribution: Only 10% to 40% (with bank loan financing available for up to 30%).\n• Up to 25-year lifespan for solar panels with minimal operational maintenance.\n• Extra income under Component C by selling surplus solar electricity generated during non-pumping hours to DISCOM.",
        "benefits_hi": "• 60% कुल सरकारी सब्सिडी (30% केंद्र सरकार + 30% राज्य सरकार)।\n• किसान को केवल 10% से 40% अंशदान देना होता है (जिसके लिए बैंक से आसान ऋण मिल जाता है)।\n• सोलर पैनल की 25 वर्ष की गारंटी, जिससे डीजल का मासिक खर्च शून्य हो जाता है।\n• अतिरिक्त सौर बिजली डिस्कॉम को बेचकर प्रतिवर्ष ₹20,000 से ₹50,000 की अतिरिक्त आय।",
        
        "documents_en": "1. Aadhaar Card\n2. Land ownership record (Khasra / Khatauni copy)\n3. Electricity connection bill (for Component C solarization)\n4. Bank Passbook copy (Aadhaar linked)\n5. Passport size photograph\n6. Water source verification certificate",
        "documents_hi": "1. आधार कार्ड\n2. जमीन के दस्तावेज (खसरा, खतौनी नकल)\n3. बिजली बिल (घटक-सी के तहत सोलर पंप करने हेतु)\n4. बैंक पासबुक की प्रति\n5. जल स्रोत उपलब्धता का स्व-प्रमाण पत्र\n6. पासपोर्ट साइज फोटो",
        
        "how_to_apply_en": "Process operates through State Nodal Energy Agencies (e.g., MP Urja Vikas Nigam, MSEDCL, Rajasthan Urja Vikas):\n1. Visit the central portal pmkusum.mnre.gov.in or your State Renewable Energy Agency portal.\n2. Submit online application with land and borewell depth details.\n3. Upload Aadhaar and land records.\n4. Pay the required farmer contribution share online after administrative approval.\n5. Empanelled solar vendor installs pump, tested and certified by state engineers.",
        "how_to_apply_hi": "आवेदन राज्य की ऊर्जा विकास एजेंसी के पोर्टल पर होता है:\n1. पोर्टल pmkusum.mnre.gov.in या अपने राज्य के अक्षय ऊर्जा पोर्टल (जैसे ऊर्जा विकास निगम) पर जाएं।\n2. ऑनलाइन फॉर्म में खेत का रकबा, बोरवेल की गहराई और आवश्यक पंप क्षमता (3, 5 या 7.5 HP) चुनें।\n3. आधार कार्ड और खतौनी अपलोड करें।\n4. पात्रता सूची में नाम आने पर किसान हिस्से की राशि जमा करें।\n5. अधिकृत कंपनी द्वारा खेत पर सोलर पंप स्थापित कर दिया जाएगा।",
        
        "official_website": "https://pmkusum.mnre.gov.in",
        
        "status_check_en": "Login to your State Energy Agency PM-KUSUM portal using Application ID or Mobile Number to check allotment, payment receipt, and vendor dispatch status.",
        "status_check_hi": "राज्य ऊर्जा पोर्टल पर अपनी आवेदन संख्या या मोबाइल नंबर से लॉगिन कर सोलर पंप आवंटन और स्थापना की स्थिति जांचें।",
        
        "conditions_en": "Important Rules:\n• Beware of fraudulent phishing websites promising solar pumps; apply strictly through official .gov.in or .nic.in portals.\n• Subsidy applies up to 7.5 HP pumps; pumps of higher capacity receive central assistance restricted to 7.5 HP benchmark rates.",
        "conditions_hi": "महत्वपूर्ण नियम एवं शर्तें:\n• फर्जी या धोखाधड़ी वाली वेबसाइटों से सावधान रहें; केवल आधिकारिक राज्य ऊर्जा विभाग या gov.in पोर्टल से ही आवेदन करें।\n• सब्सिडी अधिकतम 7.5 एचपी तक के पंपों पर लागू है; अधिक क्षमता वाले पंपों पर केंद्रीय सहायता 7.5 एचपी तक ही सीमित रहती है।"
    },

    {
        "id": "smam",
        "name_en": "Sub-Mission on Agricultural Mechanization (SMAM / Agrimachinery)",
        "name_hi": "कृषि यंत्रीकरण उप-मिशन (SMAM / कृषि यंत्र सब्सिडी)",
        "icon": "🚜",
        "status": "Active",
        "status_hi": "सक्रिय (Active)",
        "last_verified": "November 2026",
        "category": "Farm Machinery & Mechanization",
        "short_desc_en": "Provides 40% to 50% direct subsidy on purchase of modern farm machinery (Tractors, Rotavators, Seed drills, Harvesters) and up to 80% for Custom Hiring Centres.",
        "short_desc_hi": "ट्रैक्टर, रोटावेटर, सीड ड्रिल, थ्रेशर खरीदने पर 40% से 50% सरकारी सब्सिडी तथा कस्टम हायरिंग सेंटर पर 80% तक सहायता।",
        "eligibility_summary_en": "All categories of farmers. Higher 50% subsidy allocated for Small/Marginal, SC/ST, and Women farmers.",
        "eligibility_summary_hi": "सभी किसान। लघु, सीमांत, महिला एवं अनुसूचित जाति/जनजाति के किसानों को 50% तक विशेष वरीयता अनुदान।",
        "main_benefits_en": "Direct Benefit Transfer (DBT) subsidy of 40-50% on certified agricultural machinery; up to ₹10 Lakh subsidy for setting up village-level Custom Hiring Centres.",
        "main_benefits_hi": "कृषि यंत्रों पर 40% से 50% तक सीधा डीबीटी अनुदान। गांव में कृषि मशीनरी बैंक (CHC) खोलने पर ₹10 लाख तक की भारी सब्सिडी।",
        
        "overview_en": "SMAM is an initiative by the Ministry of Agriculture to promote modern agricultural equipment among smallholders and offset adverse economies of scale by establishing village machinery hubs.",
        "overview_hi": "किसानों की मेहनत और समय बचाने तथा खेती को आधुनिक बनाने हेतु केंद्र सरकार की यह योजना आधुनिक कृषि यंत्रों की खरीद पर भारी सब्सिडी प्रदान करती है।",
        
        "objectives_en": "1. Increase the reach of farm mechanization to small and marginal farmers.\n2. Offset high capital purchase costs through direct subsidy.\n3. Establish Custom Hiring Centres (CHCs) in villages so small farmers can rent expensive equipment at affordable tariffs.\n4. Enhance crop yield through precision planting, harvesting, and residue management.",
        "objectives_hi": "1. छोटे किसानों तक आधुनिक ट्रैक्टर व मशीनरी की पहुंच बनाना।\n2. फसल अवशेष प्रबंधन (पराली जलाने से रोकना) हेतु आधुनिक सुपर सीडर व मल्चर उपलब्ध कराना।\n3. गांव में किराए पर उपकरण देने हेतु कस्टम हायरिंग सेंटर (CHC) स्थापित करना।\n4. खेती की लागत घटाना और समय पर बुवाई-कटाई सुनिश्चित करना।",
        
        "eligibility_en": "• All individual farmers possessing agricultural land.\n• Must not have received subsidy for the same equipment type within the last 5 years.\n• Small/Marginal, SC/ST, and Women farmers receive preference and higher 50% subsidy.\n• Rural youths and FPOs eligible for Custom Hiring Centre subsidies.",
        "eligibility_hi": "• सभी किसान जिनके पास खेती योग्य जमीन है।\n• पिछले 5 वर्षों में उसी कृषि यंत्र पर सरकारी अनुदान न लिया हो।\n• छोटे/सीमांत किसानों, महिला किसानों तथा एससी/एसटी वर्ग को 50% तक अनुदान मिलता है।\n• ग्रामीण युवा व एफपीओ कस्टम हायरिंग सेंटर हेतु ₹10 लाख तक अनुदान के पात्र हैं।",
        
        "benefits_en": "• 40% to 50% financial subsidy credited directly to bank account via DBT.\n• Covers over 100+ farm implements: Tractors, Rotavators, Seed Drills, Laser Land Levellers, Combine Harvesters, Power Tillers, Sprayers, Super Seeders.\n• Up to 80% capital subsidy (up to ₹10 Lakh) for FPOs/Societies setting up machinery rental banks.",
        "benefits_hi": "• यंत्र की निर्धारित कीमत पर 40% से 50% की सीधी सब्सिडी (DBT)।\n• 100 से अधिक यंत्रों पर लागू: ट्रैक्टर, रोटावेटर, कल्टीवेटर, लेजर लैंड लेवलर, हैप्पी सीडर, पावर टिलर, रीपर, स्प्रेयर पंप।\n• गांव में किराए का सेंटर (Custom Hiring Center) खोलने हेतु ₹10 लाख तक की 80% तक सब्सिडी।",
        
        "documents_en": "1. Aadhaar Card\n2. Land Revenue Document (Khasra / Khatauni copy)\n3. Bank Passbook copy (Aadhaar linked)\n4. Caste Certificate (for SC/ST category)\n5. Tractor Registration Certificate (RC) (if applying for tractor-driven implements)\n6. Mobile number linked with Aadhaar",
        "documents_hi": "1. आधार कार्ड\n2. जमीन की खतौनी / खसरा नकल\n3. बैंक पासबुक प्रति (डीबीटी सक्रिय)\n4. जाति प्रमाण पत्र (एससी/एसटी वर्ग हेतु)\n5. ट्रैक्टर की आरसी (RC - यदि ट्रैक्टर चलित यंत्र खरीदना हो)\n6. मोबाइल नंबर",
        
        "how_to_apply_en": "Online Process:\n1. Visit the central Agrimachinery portal: agrimachinery.nic.in (or state dbt portal like MP dbt.mpdage.org, UP upagriculture.com).\n2. Click 'Registration' > Choose 'Farmer'.\n3. Enter Aadhaar number and complete e-KYC.\n4. Select the target machinery, district, and preferred authorized dealer.\n5. Submit application. When lottery/selection list is drawn, an approval token is issued.\n6. Purchase machine from empanelled dealer, upload invoice, and receive subsidy via DBT.",
        "how_to_apply_hi": "ऑनलाइन प्रक्रिया:\n1. आधिकारिक पोर्टल agrimachinery.nic.in या राज्य के कृषि यंत्र डीबीटी पोर्टल पर जाएं।\n2. 'Registration' में जाकर 'Farmer' विकल्प चुनें और आधार ई-केवाईसी करें।\n3. इच्छित कृषि यंत्र (जैसे रोटावेटर/सीडर) और अपने जिले का चयन करें।\n4. लॉटरी/चयन सूची में नाम आने पर परमिट (क्रय आदेश) जारी होता है।\n5. अधिकृत डीलर से यंत्र खरीदकर बिल पोर्टल पर अपलोड करें; सब्सिडी सीधे बैंक में आएगी।",
        
        "official_website": "https://agrimachinery.nic.in",
        
        "status_check_en": "Visit agrimachinery.nic.in > Click 'Tracking' > Enter Application Reference Number to view approval, token status, and subsidy disbursement.",
        "status_check_hi": "agrimachinery.nic.in पर जाकर 'Tracking' विकल्प में अपना आवेदन नंबर डालकर लॉटरी व सब्सिडी की स्थिति देखें।",
        
        "conditions_en": "Important Rules:\n• Equipment must be tested and certified by designated government FMTTI (Farm Machinery Training and Testing Institute).\n• Purchase must strictly be made from authorized registered dealers within the token validity deadline.",
        "conditions_hi": "महत्वपूर्ण नियम एवं शर्तें:\n• कृषि यंत्र सरकारी अधिकृत परीक्षण संस्थान (FMTTI) द्वारा परीक्षित एवं प्रमाणित होना चाहिए।\n• टोकन जारी होने की निर्धारित समय सीमा के भीतर अधिकृत डीलर से ही खरीद करना अनिवार्य है।"
    },

    {
        "id": "rkvy",
        "name_en": "Rashtriya Krishi Vikas Yojana (RKVY - PM-RKVY)",
        "name_hi": "राष्ट्रीय कृषि विकास योजना (PM-RKVY / रफ्तार)",
        "icon": "📈",
        "status": "Active",
        "status_hi": "सक्रिय (Active)",
        "last_verified": "November 2026",
        "category": "Holistic Agricultural Development",
        "short_desc_en": "Centrally sponsored umbrella scheme empowering states to design district-specific agricultural plans, agribusiness incubation, and farm infrastructure projects.",
        "short_desc_hi": "किसानों की समग्र आय वृद्धि, एग्री-स्टार्टअप इन्क्यूबेशन, बीज उत्पादन व स्थानीय कृषि अवसंरचना विकास हेतु विशेष योजना।",
        "eligibility_summary_en": "Farmers, Producer groups, Agri-startups, and rural entrepreneurs participating in state-sponsored agriculture and allied sector projects.",
        "eligibility_summary_hi": "किसान, कृषि उद्यमी, एग्री-स्टार्टअप, स्वयं सहायता समूह एवं कृषि क्लस्टर।",
        "main_benefits_en": "Financial grants up to ₹25 Lakh for innovative agriculture start-ups; subsidies for certified seed production, post-harvest units, and farm ponds.",
        "main_benefits_hi": "इनोवेटिव एग्री-स्टार्टअप को ₹25 लाख तक की सीड फंडिंग ग्रांट; प्रमाणित बीज उत्पादन, खेत तालाब और बागवानी पर विशेष अनुदान।",
        
        "overview_en": "RKVY-RAFTAAR is an umbrella scheme operationalized to make farming a remunerative economic activity by strengthening infrastructure, mitigating risk, and promoting agri-business entrepreneurship.",
        "overview_hi": "यह योजना राज्यों को उनकी स्थानीय जलवायु और भौगोलिक परिस्थितियों के अनुसार कृषि विकास योजनाएं बनाने, बीज बैंक स्थापित करने और युवाओं को एग्री-बिजनेस शुरू करने हेतु वित्तीय सहायता देती है।",
        
        "objectives_en": "1. Provide flexibility and autonomy to States in planning and executing agriculture development programs.\n2. Incentivize agri-entrepreneurship and youth employment in rural agribusinesses.\n3. Strengthen localized farm infrastructure, water harvesting, and certified seed hubs.",
        "objectives_hi": "1. राज्यों की स्थानीय प्राथमिकताओं के अनुसार कृषि और संबद्ध क्षेत्रों का समग्र विकास।\n2. ग्रामीण युवाओं को कृषि व्यवसाय और एग्री-स्टार्टअप शुरू करने हेतु अनुदान देना।\n3. प्रमाणित बीज उत्पादन, जैविक खाद इकाइयों और खेत-तालाब निर्माण में मदद करना।",
        
        "eligibility_en": "• Individual farmers and Farmer Producer Organizations (FPOs).\n• Rural youths and agri-graduates setting up agricultural enterprises.\n• Beneficiaries must reside in target districts notified under State RKVY projects.",
        "eligibility_hi": "• व्यक्तिगत किसान, एफपीओ और महिला स्वयं सहायता समूह।\n• कृषि स्नातक और ग्रामीण युवा जो कृषि क्षेत्र में नया स्टार्टअप या उद्यम शुरू करना चाहते हैं।\n• संबंधित जिले की राज्य कृषि विकास परियोजना के अंतर्गत पंजीकृत किसान।",
        
        "benefits_en": "• Idea Stage Agri-startups: Grant-in-aid up to ₹5 Lakh under Agripreneurship Orientation.\n• Seed Stage Agri-startups: Grant-in-aid up to ₹25 Lakh.\n• Farmers receive capital subsidies for certified seed production, polyhouses, shade nets, micro-cold rooms, and community farm ponds.",
        "benefits_hi": "• एग्री-स्टार्टअप हेतु ₹5 लाख से ₹25 लाख तक की सरकारी ग्रांट (Grant-in-Aid)।\n• किसानों को पॉलीहाउस, शेडनेट हाउस, बीज उत्पादन और खेत तालाब निर्माण पर 50% तक अनुदान।\n• कृषि मूल्य संवर्धन और ब्रांडिंग में वित्तीय मदद।",
        
        "documents_en": "1. Aadhaar Card\n2. Land Records / Business Registration documents\n3. Detailed Project Proposal / Business Plan\n4. Bank account statement with IFSC\n5. Educational / Experience certificate (for startup grants)",
        "documents_hi": "1. आधार कार्ड\n2. जमीन के कागजात या व्यापार पंजीकरण प्रमाण\n3. विस्तृत प्रोजेक्ट प्रस्ताव / बिजनेस प्लान\n4. बैंक खाता विवरण\n5. पासपोर्ट साइज फोटो",
        
        "how_to_apply_en": "Online Process:\n1. For Agri-startup grants: Apply via designated Knowledge Partners (KVKs, ICAR, IARI, MANAGE Hyderabad, CCSHAU) at rkvy.nic.in.\n2. For Farm subsidies: Apply via your State Agriculture Department's integrated portal.\n\nOffline Process:\nContact your District Agriculture Officer (DAO) or Project Director (ATMA) for local RKVY project guidelines and application windows.",
        "how_to_apply_hi": "प्रक्रिया:\n1. एग्री-स्टार्टअप ग्रांट हेतु पोर्टल rkvy.nic.in पर मान्यता प्राप्त नॉलेज पार्टनर (जैसे MANAGE, ICAR संस्थान) के माध्यम से ऑनलाइन आवेदन करें।\n2. कृषि अवसंरचना व पॉलीहाउस अनुदान हेतु अपने जिले के उप-संचालक कृषि या 'आत्मा' (ATMA) कार्यालय से संपर्क करें।",
        
        "official_website": "https://rkvy.nic.in",
        
        "status_check_en": "Login to rkvy.nic.in or your State Agriculture portal using your Project Reference Number.",
        "status_check_hi": "rkvy.nic.in पोर्टल पर अपने प्रोजेक्ट आवेदन नंबर से प्रगति रिपोर्ट व अनुदान आवंटन जांचें।",
        
        "conditions_en": "Important Rules:\n• Grant funds for startups are disbursed in tranches strictly linked to milestone verification.\n• Double-dipping across multiple central schemes for the exact same asset without convergence approval is prohibited.",
        "conditions_hi": "महत्वपूर्ण नियम एवं शर्तें:\n• स्टार्टअप और परियोजनाओं हेतु अनुदान राशि कार्य सत्यापन के आधार पर किस्तों में जारी की जाती है।\n• बिना पूर्व अनुमति के एक ही मशीनरी या संपत्ति पर एक से अधिक केंद्रीय योजनाओं से दोहरा लाभ लेना प्रतिबंधित है।"
    }
]
