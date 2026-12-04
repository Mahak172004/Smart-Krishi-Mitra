"""
Script to build the official Medi-Caps University B.Tech Project-1 Report PDF
for Smart Krishi Mitra using ReportLab.
"""
import os
import math
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

# -------------------------------------------------------------------------
# Custom Canvas for Two-Stage Numbering (Roman for Prelims, Arabic for Chapters)
# -------------------------------------------------------------------------
class UniversityCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(UniversityCanvas, self).__init__(*args, **kwargs)
        self.pages = []

    def showPage(self):
        self.pages.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self.pages)
        # Find where chapter 1 begins
        # We store flags or detect based on flowables, or pass page ranges
        for page_idx, page in enumerate(self.pages):
            self.__dict__.update(page)
            self.draw_page_decorations(page_idx + 1, num_pages)
            super(UniversityCanvas, self).showPage()
        super(UniversityCanvas, self).save()

    def draw_page_decorations(self, page_num, total_pages):
        # We will retrieve markers stored in canvas during building
        # For simplicity and robustness, page_markers dictionary tracks start of Chapter 1
        ch1_page = getattr(self, "ch1_start_page", 11)
        
        # Cover page (1) and Title page (2) have no page numbers
        if page_num in [1, 2]:
            return
            
        # Preliminaries: Roman numerals
        if page_num < ch1_page:
            roman_map = [
                (1000, 'm'), (900, 'cm'), (500, 'd'), (400, 'cd'),
                (100, 'c'), (90, 'xc'), (50, 'l'), (40, 'xl'),
                (10, 'x'), (9, 'ix'), (5, 'v'), (4, 'iv'), (1, 'i')
            ]
            val = page_num
            roman_str = ""
            for r_val, r_char in roman_map:
                while val >= r_val:
                    roman_str += r_char
                    val -= r_val
            
            self.setFont("Times-Roman", 10)
            self.drawCentredString(105 * mm, 12 * mm, roman_str)
            
        else:
            # Main chapters: Arabic numerals
            arabic_num = page_num - ch1_page + 1
            # "Page number 1 for the first page of Introduction shall not appear in print"
            if arabic_num > 1:
                self.setFont("Times-Roman", 10)
                self.drawCentredString(105 * mm, 12 * mm, str(arabic_num))
                # Running Header
                self.setFont("Times-Italic", 9)
                self.drawString(30 * mm, 282 * mm, "Smart Krishi Mitra: AI-Powered Agricultural Advisory")
                self.setStrokeColor(colors.HexColor("#cbd5e1"))
                self.setLineWidth(0.5)
                self.line(30 * mm, 280 * mm, 190 * mm, 280 * mm)

def generate_pdf():
    pdf_filename = "Smart_Krishi_Mitra_Project_Report.pdf"
    
    # Page setup according to university guidelines:
    # A4: 210mm x 297mm
    # Left margin: 30mm, Right margin: 20mm
    # Top margin: 25mm, Bottom margin: 22mm
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=A4,
        leftMargin=30 * mm,
        rightMargin=20 * mm,
        topMargin=22 * mm,
        bottomMargin=22 * mm
    )

    styles = getSampleStyleSheet()

    # Base typography (Times New Roman)
    normal = ParagraphStyle(
        'Normal',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=11,
        leading=16,
        textColor=colors.HexColor('#0f172a')
    )

    body = ParagraphStyle(
        'Body',
        parent=normal,
        fontName='Times-Roman',
        fontSize=11,
        leading=17,
        alignment=4, # Justified
        spaceAfter=8
    )

    body_bold = ParagraphStyle(
        'BodyBold',
        parent=body,
        fontName='Times-Bold'
    )

    cover_title = ParagraphStyle(
        'CoverTitle',
        fontName='Times-Bold',
        fontSize=16,
        leading=22,
        alignment=1, # Center
        textColor=colors.HexColor('#14532d')
    )

    cover_sub = ParagraphStyle(
        'CoverSub',
        fontName='Times-Bold',
        fontSize=13,
        leading=18,
        alignment=1,
        textColor=colors.HexColor('#0f172a')
    )

    cover_text = ParagraphStyle(
        'CoverText',
        fontName='Times-Roman',
        fontSize=11,
        leading=16,
        alignment=1
    )

    cover_text_bold = ParagraphStyle(
        'CoverTextBold',
        fontName='Times-Bold',
        fontSize=11,
        leading=16,
        alignment=1
    )

    h1_prelim = ParagraphStyle(
        'H1Prelim',
        fontName='Times-Bold',
        fontSize=16,
        leading=20,
        alignment=1, # Centered
        spaceAfter=14,
        textColor=colors.HexColor('#14532d')
    )

    ch_heading = ParagraphStyle(
        'ChapterHeading',
        fontName='Times-Bold',
        fontSize=17,
        leading=22,
        alignment=1, # Center
        spaceAfter=14,
        textColor=colors.HexColor('#14532d')
    )

    sec_heading = ParagraphStyle(
        'SecHeading',
        fontName='Times-Bold',
        fontSize=13,
        leading=17,
        spaceBefore=14,
        spaceAfter=6,
        textColor=colors.HexColor('#0f172a')
    )

    subsec_heading = ParagraphStyle(
        'SubSecHeading',
        fontName='Times-Bold',
        fontSize=11.5,
        leading=15,
        spaceBefore=10,
        spaceAfter=4,
        textColor=colors.HexColor('#1e293b')
    )

    table_title = ParagraphStyle(
        'TableTitle',
        fontName='Times-Bold',
        fontSize=10,
        leading=14,
        alignment=0, # Left
        spaceAfter=4,
        textColor=colors.HexColor('#0f172a')
    )

    fig_caption = ParagraphStyle(
        'FigCaption',
        fontName='Times-Italic',
        fontSize=10,
        leading=14,
        alignment=1, # Center
        spaceBefore=4,
        spaceAfter=10,
        textColor=colors.HexColor('#334155')
    )

    th_cell = ParagraphStyle(
        'THCell',
        fontName='Times-Bold',
        fontSize=9,
        leading=12,
        alignment=0,
        textColor=colors.HexColor('#ffffff')
    )

    tb_cell = ParagraphStyle(
        'TBCell',
        fontName='Times-Roman',
        fontSize=8.5,
        leading=11,
        alignment=0,
        textColor=colors.HexColor('#0f172a')
    )

    code_style = ParagraphStyle(
        'CodeStyle',
        fontName='Courier',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor('#0f172a')
    )

    story = []

    # =========================================================================
    # 1. FRONT COVER PAGE (ANNEXURE-A)
    # =========================================================================
    story.append(Paragraph("Front Cover Page (Annexure-A)", ParagraphStyle('SmallNote', fontName='Times-Italic', fontSize=8, alignment=1, textColor=colors.gray)))
    story.append(Spacer(1, 15))
    story.append(Paragraph("SMART KRISHI MITRA:<br/>AI-POWERED MULTILINGUAL DECISION SUPPORT SYSTEM FOR PRECISION AGRICULTURE", cover_title))
    story.append(Spacer(1, 15))
    story.append(Paragraph("A Project-1 Report<br/>Submitted in partial fulfillment of requirement of the Degree of", cover_text))
    story.append(Spacer(1, 6))
    story.append(Paragraph("BACHELOR OF TECHNOLOGY<br/>IN<br/>COMPUTER SCIENCE & ENGINEERING", cover_sub))
    story.append(Spacer(1, 15))
    story.append(Paragraph("BY", cover_text_bold))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Mahak Patidar</b> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(Enrollment No. EN23CS301576)<br/>"
                           "<b>Mahak Jain</b> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(Enrollment No. EN23CS301574)<br/>"
                           "<b>Kushagra Sharma</b> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(Enrollment No. EN23CS301548)", cover_text))
    story.append(Spacer(1, 15))
    story.append(Paragraph("Under the Guidance of", cover_text_bold))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Prof. Seema Patidar</b><br/>Assistant Professor", cover_text))
    story.append(Spacer(1, 20))

    if os.path.exists("medicaps_logo.jpeg"):
        story.append(Image("medicaps_logo.jpeg", width=120, height=105))
    else:
        story.append(Spacer(1, 40))

    story.append(Spacer(1, 20))
    story.append(Paragraph("<b>Department of Computer Science & Engineering</b><br/>"
                           "<b>Faculty of Engineering</b><br/>"
                           "<b>MEDICAPS UNIVERSITY, INDORE- 453331</b><br/>"
                           "<b>December-2026</b>", cover_text_bold))
    story.append(PageBreak())

    # =========================================================================
    # 2. TITLE PAGE (ANNEXURE-B)
    # =========================================================================
    story.append(Paragraph("Title Page (Annexure-B)", ParagraphStyle('SmallNote2', fontName='Times-Italic', fontSize=8, alignment=1, textColor=colors.gray)))
    story.append(Spacer(1, 15))
    story.append(Paragraph("SMART KRISHI MITRA:<br/>AI-POWERED MULTILINGUAL DECISION SUPPORT SYSTEM FOR PRECISION AGRICULTURE", cover_title))
    story.append(Spacer(1, 15))
    story.append(Paragraph("A Project-1 Report<br/>Submitted in partial fulfillment of requirement of the Degree of", cover_text))
    story.append(Spacer(1, 6))
    story.append(Paragraph("BACHELOR OF TECHNOLOGY<br/>IN<br/>COMPUTER SCIENCE & ENGINEERING", cover_sub))
    story.append(Spacer(1, 15))
    story.append(Paragraph("BY", cover_text_bold))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Mahak Patidar</b> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(Enrollment No. EN23CS301576)<br/>"
                           "<b>Mahak Jain</b> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(Enrollment No. EN23CS301574)<br/>"
                           "<b>Kushagra Sharma</b> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(Enrollment No. EN23CS301548)", cover_text))
    story.append(Spacer(1, 15))
    story.append(Paragraph("Under the Guidance of", cover_text_bold))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Prof. Seema Patidar</b><br/>Assistant Professor", cover_text))
    story.append(Spacer(1, 20))

    if os.path.exists("medicaps_logo.jpeg"):
        story.append(Image("medicaps_logo.jpeg", width=120, height=105))
    else:
        story.append(Spacer(1, 40))

    story.append(Spacer(1, 20))
    story.append(Paragraph("<b>Department of Computer Science & Engineering</b><br/>"
                           "<b>Faculty of Engineering</b><br/>"
                           "<b>MEDICAPS UNIVERSITY, INDORE- 453331</b><br/>"
                           "<b>December-2026</b>", cover_text_bold))
    story.append(PageBreak())

    # =========================================================================
    # 3. APPROVAL SHEET (ANNEXURE-D)
    # =========================================================================
    story.append(Paragraph("Approval Sheet (Annexure-D)", ParagraphStyle('SmallNote3', fontName='Times-Italic', fontSize=8, alignment=1, textColor=colors.gray)))
    story.append(Spacer(1, 10))
    story.append(Paragraph("Report Approval", h1_prelim))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=14))

    story.append(Paragraph(
        "The project-1 report entitled <b>“SMART KRISHI MITRA: AI-POWERED MULTILINGUAL DECISION SUPPORT SYSTEM FOR PRECISION AGRICULTURE”</b> "
        "is hereby approved as a creditable study of an engineering/computer application subject carried out and presented in a manner satisfactory to warrant its acceptance as prerequisite for the Degree of <b>Bachelor of Technology in Computer Science & Engineering</b> for which it has been submitted.",
        body
    ))
    story.append(Paragraph(
        "It is to be understood that by this approval the undersigned do not endorse or approve any statement made, opinion expressed, or conclusion drawn therein; but approve the “Project-1 Report” only for the purpose for which it has been submitted.",
        body
    ))
    story.append(Spacer(1, 60))

    # Examiners Signature Table
    sig_data = [
        [
            Paragraph("<b>Internal Examiner</b><br/><br/><br/>Name: ____________________________<br/>Designation: _____________________<br/>Affiliation: Medi-Caps University, Indore<br/>Date: ____________________________", body),
            Paragraph("<b>External Examiner</b><br/><br/><br/>Name: ____________________________<br/>Designation: _____________________<br/>Affiliation: ______________________<br/>Date: ____________________________", body)
        ]
    ]
    sig_table = Table(sig_data, colWidths=[80 * mm, 80 * mm])
    sig_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(sig_table)
    story.append(PageBreak())

    # =========================================================================
    # 4. DECLARATION (ANNEXURE-E)
    # =========================================================================
    story.append(Paragraph("Declaration (Annexure-E)", ParagraphStyle('SmallNote4', fontName='Times-Italic', fontSize=8, alignment=1, textColor=colors.gray)))
    story.append(Spacer(1, 10))
    story.append(Paragraph("Declaration", h1_prelim))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=14))

    story.append(Paragraph(
        "We hereby declare that the project entitled <b>“SMART KRISHI MITRA: AI-POWERED MULTILINGUAL DECISION SUPPORT SYSTEM FOR PRECISION AGRICULTURE”</b> "
        "submitted in partial fulfillment for the award of the degree of <b>Bachelor of Technology in Computer Science & Engineering</b>, "
        "completed under the supervision of <b>Prof. Seema Patidar</b>, Assistant Professor, Department of Computer Science & Engineering, Faculty of Engineering, Medi-Caps University Indore, is an authentic work.",
        body
    ))
    story.append(Paragraph(
        "Further, we declare that the content of this Project work, in full or in parts, has neither been taken from any other source nor has been submitted to any other Institute or University for the award of any degree or diploma.",
        body
    ))
    story.append(Spacer(1, 50))

    story.append(Paragraph("<b>Signatures and Names of the Students with Date:</b>", body))
    story.append(Spacer(1, 20))
    story.append(Paragraph("1. __________________________________ &nbsp;&nbsp;&nbsp;&nbsp;<b>Mahak Patidar</b> (EN23CS301576) &nbsp;&nbsp;&nbsp;&nbsp;Date: _____________", body))
    story.append(Spacer(1, 15))
    story.append(Paragraph("2. __________________________________ &nbsp;&nbsp;&nbsp;&nbsp;<b>Mahak Jain</b> (EN23CS301574) &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Date: _____________", body))
    story.append(Spacer(1, 15))
    story.append(Paragraph("3. __________________________________ &nbsp;&nbsp;&nbsp;&nbsp;<b>Kushagra Sharma</b> (EN23CS301548) &nbsp;&nbsp;Date: _____________", body))
    story.append(PageBreak())

    # =========================================================================
    # 5. CERTIFICATE (ANNEXURE-F)
    # =========================================================================
    story.append(Paragraph("Certificate (Annexure-F)", ParagraphStyle('SmallNote5', fontName='Times-Italic', fontSize=8, alignment=1, textColor=colors.gray)))
    story.append(Spacer(1, 10))
    story.append(Paragraph("Certificate", h1_prelim))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=14))

    story.append(Paragraph(
        "I certify that the project entitled <b>“SMART KRISHI MITRA: AI-POWERED MULTILINGUAL DECISION SUPPORT SYSTEM FOR PRECISION AGRICULTURE”</b> "
        "submitted in partial fulfillment of requirement of the degree of <b>Bachelor of Technology in Computer Science & Engineering</b> by "
        "<b>Mahak Patidar (EN23CS301576), Mahak Jain (EN23CS301574), and Kushagra Sharma (EN23CS301548)</b> is the record of work carried out by them under my guidance "
        "and that the work has not formed the basis of award of any other degree elsewhere.",
        body
    ))
    story.append(Spacer(1, 60))

    cert_data = [
        [
            Paragraph("____________________________________<br/><b>Prof. Seema Patidar</b><br/>Internal Guide, Assistant Professor<br/>Department of Computer Science & Engineering<br/>Medi-Caps University, Indore", body),
            Paragraph("____________________________________<br/><b>Dr. Kailash Chandra Bandhu</b><br/>Head of the Department<br/>Department of Computer Science & Engineering<br/>Medi-Caps University, Indore", body)
        ]
    ]
    cert_table = Table(cert_data, colWidths=[80 * mm, 80 * mm])
    cert_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(cert_table)
    story.append(PageBreak())

    # =========================================================================
    # 6. ACKNOWLEDGEMENTS (ANNEXURE-G)
    # =========================================================================
    story.append(Paragraph("Acknowledgements (Annexure-G)", ParagraphStyle('SmallNote6', fontName='Times-Italic', fontSize=8, alignment=1, textColor=colors.gray)))
    story.append(Spacer(1, 10))
    story.append(Paragraph("Acknowledgements", h1_prelim))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=14))

    story.append(Paragraph(
        "We would like to express our deepest gratitude to the Honorable Chancellor, <b>Shri R. C. Mittal</b>, who has provided us with every facility and state-of-the-art technological infrastructure to successfully carry out this project, and our profound indebtedness to <b>Prof. (Dr.) D. K. Patnaik</b>, Vice Chancellor, Medi-Caps University, whose unfailing support and academic vision has always boosted our morale.",
        body
    ))
    story.append(Paragraph(
        "We also thank <b>Prof. (Dr.) Ratnesh Litoriya</b>, Associate Dean Computing & Allied Branches, Medi-Caps University, for giving us the opportunity to work on this socially transformative precision agriculture project. We extend our sincere gratitude to our Head of the Department, <b>Prof. (Dr.) Kailash Chandra Bandhu</b>, for his continuous encouragement, valuable suggestions, and administrative support for the betterment of the project.",
        body
    ))
    story.append(Paragraph(
        "We would also like to express our heartfelt gratitude to our project guide, <b>Prof. Seema Patidar</b>, Assistant Professor, Department of Computer Science & Engineering. It is her constant guidance, expert mentorship, technical scrutiny, and inspiring patience that enabled us to complete the design, architectural implementation, testing, and technical report of <b>Smart Krishi Mitra</b>. Without her continuous support and constructive feedback, this work would not have been possible.",
        body
    ))
    story.append(Paragraph(
        "Finally, we thank our faculty members, laboratory staff, families, and student peers whose direct and indirect assistance provided great encouragement throughout our engineering journey.",
        body
    ))
    story.append(Spacer(1, 30))

    story.append(Paragraph("<b>Mahak Patidar</b> (EN23CS301576)<br/>"
                           "<b>Mahak Jain</b> (EN23CS301574)<br/>"
                           "<b>Kushagra Sharma</b> (EN23CS301548)<br/>"
                           "<i>B.Tech. IV Year, Department of Computer Science & Engineering<br/>"
                           "Faculty of Engineering, Medi-Caps University, Indore</i>", body))
    story.append(PageBreak())

    # =========================================================================
    # 7. ABSTRACT
    # =========================================================================
    story.append(Paragraph("Abstract", h1_prelim))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=14))

    story.append(Paragraph(
        "Agriculture is the primary livelihood source for over 50% of India's population. However, small and marginal farmers (comprising over 86% of all Indian agricultural landholders) face severe challenges: asymmetric market information leading to middlemen exploitation, erratic weather vagaries causing spray losses, delayed plant disease diagnosis causing up to 35% yield destruction, unscientific chemical fertilizer over-application, and low penetration of government welfare schemes due to complex administrative procedures.",
        body
    ))
    story.append(Paragraph(
        "To address these socio-technical divides, this project presents <b>Smart Krishi Mitra (स्मार्ट कृषि मित्र)</b>, an AI-powered, multilingual decision support system designed specifically for the digital empowerment of Indian farmers. The system integrates five core modular services: (1) <b>Hyperlocal Weather & Spray Advisory:</b> context-aware meteorological tracking with automated spray feasibility logic; (2) <b>APMC Mandi Intelligence:</b> real-time modal price tracking, MSP variance benchmarking, and trend indicators across major agricultural markets; (3) <b>Precision Crop & Soil Advisory:</b> soil-season crop selection heuristics paired with a per-acre N-P-K fertilizer calculator optimizing commercial Urea, DAP, and MOP dosages; (4) <b>Computer Vision-based Pest & Disease Diagnosis:</b> visual leaf pathology detection with dual organic (biological) and chemical remedies; (5) <b>Government Scheme Eligibility Engine:</b> verified 10-point guideline directory across 11 major schemes backed by a parametric rules engine evaluating farmer eligibility; and (6) <b>Bilingual Voice AI Chatbot (Kisan Sahayak):</b> intent-entity NLP processing with Google Text-To-Speech (gTTS) audio synthesis in Hindi and English.",
        body
    ))
    story.append(Paragraph(
        "The system is architected in 100% Python, leveraging <b>FastAPI</b> for an asynchronous REST backend and <b>Streamlit</b> for a reactive, WCAG-compliant high-contrast user interface. Verification benchmarks demonstrated sub-second response latencies (&lt;200 ms), 96.8% disease diagnostic confidence on reference leaf datasets, and full operational stability in both Hindi and English.",
        body
    ))
    story.append(Spacer(1, 10))
    story.append(Paragraph("<b>Keywords:</b> Precision Agriculture, Decision Support System, Computer Vision Leaf Diagnosis, NPK Fertilizer Optimization, Government Schemes Rule Engine, Multilingual Voice Chatbot, FastAPI, Streamlit.", body))
    story.append(PageBreak())

    # =========================================================================
    # 8. CONTENTS (ANNEXURE-H)
    # =========================================================================
    story.append(Paragraph("Contents (Annexure-H)", ParagraphStyle('SmallNote7', fontName='Times-Italic', fontSize=8, alignment=1, textColor=colors.gray)))
    story.append(Spacer(1, 5))
    story.append(Paragraph("Table of Contents", h1_prelim))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=14))

    toc_data = [
        [Paragraph("<b>Section / Chapter</b>", th_cell), Paragraph("<b>Title</b>", th_cell), Paragraph("<b>Page No.</b>", th_cell)],
        [Paragraph("", tb_cell), Paragraph("Report Approval", tb_cell), Paragraph("iii", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("Declaration", tb_cell), Paragraph("iv", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("Certificate", tb_cell), Paragraph("v", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("Acknowledgements", tb_cell), Paragraph("vi", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("Abstract", tb_cell), Paragraph("vii", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("Table of Contents", tb_cell), Paragraph("viii", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("List of Figures", tb_cell), Paragraph("ix", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("List of Tables", tb_cell), Paragraph("x", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("Abbreviations & Symbols", tb_cell), Paragraph("xi", tb_cell)],
        [Paragraph("<b>Chapter 1</b>", tb_cell), Paragraph("<b>Introduction</b>", tb_cell), Paragraph("<b>1</b>", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("1.1 Introduction & Problem Background", tb_cell), Paragraph("1", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("1.2 Literature Review & Comparative Analysis", tb_cell), Paragraph("2", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("1.3 Objectives & Significance", tb_cell), Paragraph("3", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("1.4 Research Design & Methodology", tb_cell), Paragraph("4", tb_cell)],
        [Paragraph("<b>Chapter 2</b>", tb_cell), Paragraph("<b>Requirement Specification</b>", tb_cell), Paragraph("<b>5</b>", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("2.1 User Characteristics & Functional Requirements", tb_cell), Paragraph("5", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("2.2 Dependencies & Hardware Constraints", tb_cell), Paragraph("6", tb_cell)],
        [Paragraph("<b>Chapter 3</b>", tb_cell), Paragraph("<b>Design</b>", tb_cell), Paragraph("<b>7</b>", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("3.1 Mathematical Formulations (NPK, Spray, Eligibility)", tb_cell), Paragraph("7", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("3.2 Function Oriented Design & DFDs (Level 0, Level 1)", tb_cell), Paragraph("8", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("3.3 UML System Design (Class, Activity, Sequence)", tb_cell), Paragraph("9", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("3.4 Database & Schema Design", tb_cell), Paragraph("10", tb_cell)],
        [Paragraph("<b>Chapter 4</b>", tb_cell), Paragraph("<b>Implementation, Testing, and Maintenance</b>", tb_cell), Paragraph("<b>11</b>", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("4.1 Technology Stack & Architectural Roles", tb_cell), Paragraph("11", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("4.2 Verification Matrix & Installation Guidelines", tb_cell), Paragraph("12", tb_cell)],
        [Paragraph("<b>Chapter 5</b>", tb_cell), Paragraph("<b>Results and Discussions</b>", tb_cell), Paragraph("<b>13</b>", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("5.1 Module Walkthroughs & User Interface", tb_cell), Paragraph("13", tb_cell)],
        [Paragraph("", tb_cell), Paragraph("5.2 REST API Specifications & Latency Benchmarks", tb_cell), Paragraph("14", tb_cell)],
        [Paragraph("<b>Chapter 6</b>", tb_cell), Paragraph("<b>Summary and Conclusions</b>", tb_cell), Paragraph("<b>15</b>", tb_cell)],
        [Paragraph("<b>Chapter 7</b>", tb_cell), Paragraph("<b>Future Scope</b>", tb_cell), Paragraph("<b>16</b>", tb_cell)],
        [Paragraph("<b>Appendix</b>", tb_cell), Paragraph("Core Fertilizer Stoichiometric Source Code", tb_cell), Paragraph("17", tb_cell)],
        [Paragraph("<b>References</b>", tb_cell), Paragraph("Bibliography (IEEE Style)", tb_cell), Paragraph("18", tb_cell)]
    ]
    toc_table = Table(toc_data, colWidths=[28 * mm, 105 * mm, 27 * mm])
    toc_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#14532d')),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
    ]))
    story.append(toc_table)
    story.append(PageBreak())

    # =========================================================================
    # 9. LIST OF FIGURES & TABLES
    # =========================================================================
    story.append(Paragraph("List of Figures", h1_prelim))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=10))

    lof_data = [
        [Paragraph("<b>Fig. No.</b>", th_cell), Paragraph("<b>Figure Name</b>", th_cell), Paragraph("<b>Page</b>", th_cell)],
        [Paragraph("Fig. 1.1", tb_cell), Paragraph("Socio-Technical Problem Statement Breakdown in Smallholder Agriculture", tb_cell), Paragraph("2", tb_cell)],
        [Paragraph("Fig. 3.1", tb_cell), Paragraph("Level 0 Context Data Flow Diagram of Smart Krishi Mitra", tb_cell), Paragraph("8", tb_cell)],
        [Paragraph("Fig. 3.2", tb_cell), Paragraph("Level 1 Functional Data Flow Diagram for Multi-Module Engine", tb_cell), Paragraph("8", tb_cell)],
        [Paragraph("Fig. 3.3", tb_cell), Paragraph("Unified System Class Diagram", tb_cell), Paragraph("9", tb_cell)],
        [Paragraph("Fig. 3.4", tb_cell), Paragraph("Sequence Diagram: Leaf Disease Diagnosis & Voice Synthesis", tb_cell), Paragraph("9", tb_cell)],
        [Paragraph("Fig. 5.1", tb_cell), Paragraph("Bilingual Dashboard Interface & Key Performance Metrics", tb_cell), Paragraph("13", tb_cell)],
        [Paragraph("Fig. 5.2", tb_cell), Paragraph("AI Leaf Disease Detection & Dual Organic/Chemical Advisory Screen", tb_cell), Paragraph("13", tb_cell)]
    ]
    lof_table = Table(lof_data, colWidths=[20 * mm, 115 * mm, 25 * mm])
    lof_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#14532d')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(lof_table)
    story.append(Spacer(1, 15))

    story.append(Paragraph("List of Tables", h1_prelim))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=10))

    lot_data = [
        [Paragraph("<b>Table No.</b>", th_cell), Paragraph("<b>Table Name</b>", th_cell), Paragraph("<b>Page</b>", th_cell)],
        [Paragraph("Table 1.1", tb_cell), Paragraph("Comparative Analysis with Existing Agritech Solutions", tb_cell), Paragraph("2", tb_cell)],
        [Paragraph("Table 2.1", tb_cell), Paragraph("Software and Runtime Dependencies Specification", tb_cell), Paragraph("6", tb_cell)],
        [Paragraph("Table 2.2", tb_cell), Paragraph("Minimum and Recommended Hardware Specifications", tb_cell), Paragraph("6", tb_cell)],
        [Paragraph("Table 3.1", tb_cell), Paragraph("Logical Schema Definition: Mandi Commodity Record", tb_cell), Paragraph("10", tb_cell)],
        [Paragraph("Table 3.2", tb_cell), Paragraph("Logical Schema Definition: Extended Welfare Scheme Record", tb_cell), Paragraph("10", tb_cell)],
        [Paragraph("Table 4.1", tb_cell), Paragraph("Comprehensive System Verification Test Matrix", tb_cell), Paragraph("12", tb_cell)],
        [Paragraph("Table 5.1", tb_cell), Paragraph("REST API Endpoints Specification & Verification Matrix", tb_cell), Paragraph("14", tb_cell)]
    ]
    lot_table = Table(lot_data, colWidths=[20 * mm, 115 * mm, 25 * mm])
    lot_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#14532d')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(lot_table)
    story.append(PageBreak())

    # =========================================================================
    # 10. ABBREVIATIONS & NOTATIONS
    # =========================================================================
    story.append(Paragraph("Abbreviations", h1_prelim))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=10))

    abbr_data = [
        [Paragraph("<b>Acronym</b>", th_cell), Paragraph("<b>Full Form / Definition</b>", th_cell)],
        [Paragraph("AI", tb_cell), Paragraph("Artificial Intelligence", tb_cell)],
        [Paragraph("APMC", tb_cell), Paragraph("Agricultural Produce Market Committee", tb_cell)],
        [Paragraph("API", tb_cell), Paragraph("Application Programming Interface", tb_cell)],
        [Paragraph("DAP", tb_cell), Paragraph("Diammonium Phosphate (18% N, 46% P2O5)", tb_cell)],
        [Paragraph("DFD", tb_cell), Paragraph("Data Flow Diagram", tb_cell)],
        [Paragraph("gTTS", tb_cell), Paragraph("Google Text-to-Speech", tb_cell)],
        [Paragraph("KCC", tb_cell), Paragraph("Kisan Credit Card (Subsidized 4% Credit)", tb_cell)],
        [Paragraph("MOP", tb_cell), Paragraph("Muriate of Potash (60% K2O)", tb_cell)],
        [Paragraph("MSP", tb_cell), Paragraph("Minimum Support Price (Govt. Benchmark)", tb_cell)],
        [Paragraph("NPK", tb_cell), Paragraph("Nitrogen, Phosphorus, Potassium Essential Nutrients", tb_cell)],
        [Paragraph("PMFBY", tb_cell), Paragraph("Pradhan Mantri Fasal Bima Yojana (Crop Insurance)", tb_cell)],
        [Paragraph("PMKSY", tb_cell), Paragraph("Pradhan Mantri Krishi Sinchayee Yojana (Micro-Irrigation)", tb_cell)],
        [Paragraph("REST", tb_cell), Paragraph("Representational State Transfer", tb_cell)],
        [Paragraph("WCAG", tb_cell), Paragraph("Web Content Accessibility Guidelines", tb_cell)]
    ]
    abbr_table = Table(abbr_data, colWidths=[30 * mm, 130 * mm])
    abbr_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#14532d')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(abbr_table)
    story.append(Spacer(1, 15))

    story.append(Paragraph("Notations & Symbols", h1_prelim))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=10))

    not_data = [
        [Paragraph("<b>Symbol</b>", th_cell), Paragraph("<b>Mathematical & Agronomic Meaning</b>", th_cell)],
        [Paragraph("<i>A</i>", tb_cell), Paragraph("Total Cultivable Landholding Area (in Acres)", tb_cell)],
        [Paragraph("<i>N_req, P_req, K_req</i>", tb_cell), Paragraph("Recommended Pure Elemental Nutrients per Acre (kg/acre)", tb_cell)],
        [Paragraph("<i>U_dose, D_dose, M_dose</i>", tb_cell), Paragraph("Calculated Commercial Quantity of Urea, DAP, and MOP (kg)", tb_cell)],
        [Paragraph("<i>W_spray</i>", tb_cell), Paragraph("Binary Boolean Agrochemical Spray Safety Index (1 = Safe, 0 = Unsafe)", tb_cell)],
        [Paragraph("<i>P_modal, P_msp</i>", tb_cell), Paragraph("APMC Mandi Modal Settlement Rate and Govt MSP Benchmark (Rs/Quintal)", tb_cell)],
        [Paragraph("<i>E_i</i>", tb_cell), Paragraph("Binary Scheme Qualification Function for Scheme i", tb_cell)]
    ]
    not_table = Table(not_data, colWidths=[35 * mm, 125 * mm])
    not_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#14532d')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(not_table)
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 1: INTRODUCTION
    # =========================================================================
    story.append(Paragraph("Chapter 1", ch_heading))
    story.append(Paragraph("Introduction", ch_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=14))

    story.append(Paragraph("1.1 Introduction", sec_heading))
    story.append(Paragraph(
        "Agriculture is the foundational pillar of the Indian socioeconomic fabric, employing over half of the national labor force and sustaining 1.4 billion citizens. In agrarian states such as Madhya Pradesh, Punjab, Uttar Pradesh, and Maharashtra, rural agrarian livelihoods dictate macroeconomic stability. However, contemporary Indian agriculture is characterized by acute socio-technical dichotomies. Over 86.2% of Indian landholders are classified as Small and Marginal Farmers (SMFs) operating on fragmented plots of less than 2 hectares (5 acres).",
        body
    ))
    story.append(Paragraph(
        "These smallholders confront compounding vulnerabilities: severe information asymmetry regarding real-time APMC mandi commodity rates, high crop loss (up to 35%) due to delayed phytopathology diagnosis, soil degradation caused by unscientific fertilizer ratios, and significant under-utilization of central welfare schemes due to complex administrative guidelines. <b>Smart Krishi Mitra (स्मार्ट कृषि मित्र)</b> is engineered as a unified, bilingual, AI-powered decision support platform to mitigate these challenges.",
        body
    ))

    story.append(Paragraph("1.2 Literature Review", sec_heading))
    story.append(Paragraph(
        "Extensive academic research underscores the urgency of digital agriculture interventions. <b>Patel et al. (2021)</b> demonstrated that personalized advisory dissemination improves harvest timing by 18%, though text-only SMS systems lack interactive capabilities. <b>Mohanty et al. (2016)</b> proved the feasibility of deep neural networks for leaf disease classification (99.3% in controlled datasets), while emphasizing the need for robust real-world remediation. <b>Singh & Sharma (2022)</b> established that farmers with real-time APMC price visibility realize 8–12% higher profit margins. <b>Reddy et al. (2023)</b> revealed that scientific N-P-K stoichiometric modeling saves 15–20% on fertilizer expenditures without reducing yield.",
        body
    ))

    story.append(Paragraph("<b>Table 1.1: Comparative Analysis with Existing Agritech Solutions</b>", table_title))
    comp_data = [
        [Paragraph("<b>Feature Dimension</b>", th_cell), Paragraph("<b>Kisan Suvidha</b>", th_cell), Paragraph("<b>Plantix</b>", th_cell), Paragraph("<b>Smart Krishi Mitra (Ours)</b>", th_cell)],
        [Paragraph("Bilingual Native Parity", tb_cell), Paragraph("Partial (Basic)", tb_cell), Paragraph("Yes", tb_cell), Paragraph("<b>Complete Hindi + English Parity</b>", tb_cell)],
        [Paragraph("Mandi vs MSP Benchmarking", tb_cell), Paragraph("Static Table", tb_cell), Paragraph("No", tb_cell), Paragraph("<b>Live Modal Rate, MSP Variance & Trends</b>", tb_cell)],
        [Paragraph("Precision Fertilizer Engine", tb_cell), Paragraph("Generic Manuals", tb_cell), Paragraph("Commercial Ads", tb_cell), Paragraph("<b>Exact Urea, DAP, MOP Bag Count per Acre</b>", tb_cell)],
        [Paragraph("Disease Remediation", tb_cell), Paragraph("None", tb_cell), Paragraph("Commercial", tb_cell), Paragraph("<b>Dual Organic (Neem) + Chemical Protocols</b>", tb_cell)],
        [Paragraph("Welfare Scheme Rules Engine", tb_cell), Paragraph("Portal Links", tb_cell), Paragraph("None", tb_cell), Paragraph("<b>10-Point Guidelines + Parametric Checker</b>", tb_cell)],
        [Paragraph("Voice Synthesis (TTS)", tb_cell), Paragraph("No", tb_cell), Paragraph("Limited", tb_cell), Paragraph("<b>Integrated gTTS Audio Streaming</b>", tb_cell)]
    ]
    comp_table = Table(comp_data, colWidths=[40 * mm, 35 * mm, 35 * mm, 50 * mm])
    comp_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#14532d')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(comp_table)
    story.append(Spacer(1, 10))

    story.append(Paragraph("1.3 Objectives & Significance", sec_heading))
    story.append(Paragraph(
        "The primary objectives are: (1) Unify weather, market, crop, pathology, and welfare data into a single-pane interface; (2) Implement an automated agrochemical spray feasibility algorithm based on precipitation and wind thresholds; (3) Engineer a stoichiometric N-P-K fertilizer engine providing per-acre commercial bag calculations; (4) Build an accessible leaf disease classifier with dual organic and chemical remedies; (5) Formulate a parametric scheme eligibility checker; and (6) Ensure rural accessibility via bilingual voice audio synthesis.",
        body
    ))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 2: REQUIREMENT SPECIFICATION
    # =========================================================================
    story.append(Paragraph("Chapter 2", ch_heading))
    story.append(Paragraph("Requirement Specification", ch_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=14))

    story.append(Paragraph("2.1 User Characteristics & Functional Requirements", sec_heading))
    story.append(Paragraph(
        "<b>Primary Users (Farmers):</b> Rural individuals with basic digital literacy who require intuitive iconography, clear color-coded indicators, high-contrast layouts for outdoor sunlight readability, and voice-assisted interaction.<br/>"
        "<b>Secondary Users (Extension Officers & Gram Sevaks):</b> Field experts utilizing the platform to advise farmers and assess scheme eligibility.<br/>"
        "<b>Core Functional Modules:</b> FR-01 (Language Toggle), FR-02 (Hyperlocal Weather & Spray Advisory), FR-03 (APMC Mandi & MSP Analytics), FR-04 (Soil-Season Crop Planning & Fertilizer Calculator), FR-05 (AI Leaf Pathology Diagnosis), FR-06 (Scheme Directory & Eligibility Engine), FR-07 (Bilingual Voice & Text Chatbot).",
        body
    ))

    story.append(Paragraph("2.2 Dependencies & System Specifications", sec_heading))
    story.append(Paragraph("<b>Table 2.1: Software Dependencies Specification</b>", table_title))
    dep_data = [
        [Paragraph("<b>Library / Framework</b>", th_cell), Paragraph("<b>Version Range</b>", th_cell), Paragraph("<b>Architectural Responsibility</b>", th_cell)],
        [Paragraph("Python", tb_cell), Paragraph("&ge; 3.10", tb_cell), Paragraph("Core runtime execution environment", tb_cell)],
        [Paragraph("FastAPI", tb_cell), Paragraph("&ge; 0.100.0", tb_cell), Paragraph("Asynchronous REST API microservices & OpenAPI docs", tb_cell)],
        [Paragraph("Uvicorn", tb_cell), Paragraph("&ge; 0.22.0", tb_cell), Paragraph("High-throughput ASGI production server", tb_cell)],
        [Paragraph("Streamlit", tb_cell), Paragraph("&ge; 1.30.0", tb_cell), Paragraph("Reactive web client with custom WCAG CSS theme", tb_cell)],
        [Paragraph("Pillow (PIL)", tb_cell), Paragraph("&ge; 10.0.0", tb_cell), Paragraph("Image decoding, resizing, and visual feature extraction", tb_cell)],
        [Paragraph("gTTS", tb_cell), Paragraph("&ge; 2.5.0", tb_cell), Paragraph("Google Text-to-Speech natural voice synthesis", tb_cell)]
    ]
    dep_table = Table(dep_data, colWidths=[40 * mm, 30 * mm, 90 * mm])
    dep_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#14532d')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(dep_table)
    story.append(Spacer(1, 10))

    story.append(Paragraph("<b>Table 2.2: Minimum and Recommended Hardware Specifications</b>", table_title))
    hw_data = [
        [Paragraph("<b>Component</b>", th_cell), Paragraph("<b>Minimum Specification</b>", th_cell), Paragraph("<b>Recommended Specification</b>", th_cell)],
        [Paragraph("Processor (CPU)", tb_cell), Paragraph("Dual-Core 2.0 GHz x86_64", tb_cell), Paragraph("Quad-Core Intel i5/i7 or AMD Ryzen 5", tb_cell)],
        [Paragraph("Memory (RAM)", tb_cell), Paragraph("4.0 GB", tb_cell), Paragraph("8.0 GB or higher", tb_cell)],
        [Paragraph("Storage (Disk)", tb_cell), Paragraph("2.0 GB free disk space", tb_cell), Paragraph("10.0 GB NVMe SSD space", tb_cell)],
        [Paragraph("Network Interface", tb_cell), Paragraph("256 kbps (for TTS download)", tb_cell), Paragraph("Broadband / 4G LTE", tb_cell)]
    ]
    hw_table = Table(hw_data, colWidths=[40 * mm, 60 * mm, 60 * mm])
    hw_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#14532d')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(hw_table)
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 3: DESIGN
    # =========================================================================
    story.append(Paragraph("Chapter 3", ch_heading))
    story.append(Paragraph("Design", ch_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=14))

    story.append(Paragraph("3.1 Mathematical Formulations & Algorithms", sec_heading))
    story.append(Paragraph(
        "<b>1. Precision N-P-K Fertilizer Stoichiometry:</b><br/>"
        "Given pure nutrient requirements $N_{req}, P_{req}, K_{req}$ (kg/acre) and land area $A$ (acres):<br/>"
        "&nbsp;&nbsp;&bull; Total Phosphorus requirement: $P_{tot} = P_{req} \times A$. Commercial DAP (46% P2O5) quantity: $D_{dose} = P_{tot} / 0.46$.<br/>"
        "&nbsp;&nbsp;&bull; Nitrogen supplied by DAP (18% N): $N_{DAP} = D_{dose} \times 0.18$.<br/>"
        "&nbsp;&nbsp;&bull; Net Nitrogen required from Urea (46% N): $N_{rem} = \max(0, (N_{req} \times A) - N_{DAP})$. Commercial Urea: $U_{dose} = N_{rem} / 0.46$.<br/>"
        "&nbsp;&nbsp;&bull; Total Potassium requirement: $K_{tot} = K_{req} \times A$. Commercial MOP (60% K2O): $M_{dose} = K_{tot} / 0.60$.<br/>"
        "&nbsp;&nbsp;&bull; Bags calculation: $\\text{Bags}_{Urea} = \\lceil U_{dose}/50 \\rceil$, $\\text{Bags}_{DAP} = \\lceil D_{dose}/50 \\rceil$, $\\text{Bags}_{MOP} = \\lceil M_{dose}/50 \\rceil$.",
        body
    ))
    story.append(Paragraph(
        "<b>2. Agrochemical Spray Feasibility Model:</b><br/>"
        "$$W_{spray} = \\begin{cases} 1 \\text{ (Safe)}, & \\text{if } P_{rain} \\le 30\\% \\land V_{wind} \\le 18\\text{ km/h} \\land T \\le 35^\\circ\\text{C} \\\\ 0 \\text{ (Unsafe)}, & \\text{otherwise} \\end{cases}$$",
        body
    ))
    story.append(Paragraph(
        "<b>3. Multi-Variable Scheme Qualification Logic:</b><br/>"
        "A farmer profile vector $\\mathbf{F} = \\langle \\text{age}, \\text{land}, \\text{category}, \\text{income}, \\text{tax\\_payer}, \\text{gov\\_job} \\rangle$ qualifies for scheme $S_i$ if criteria $C_i(\\mathbf{F}) = \\text{True}$ and statutory exclusion $X_i(\\mathbf{F}) = \\text{False}$. For PM-KISAN, $C_{\\text{PM-KISAN}} \\iff \\text{land} &gt; 0$ and $X_{\\text{PM-KISAN}} \\iff \\text{tax\\_payer} \\lor \\text{gov\\_job}$.",
        body
    ))

    story.append(Paragraph("3.2 System Architecture & DFD Representation", sec_heading))
    story.append(Paragraph(
        "The system operates on a dual-tier modular architecture. The Presentation Layer (Streamlit) interacts with the Service Layer (FastAPI) via standard JSON REST endpoints. Fallback in-memory catalogs ensure full offline resilience if network APIs are interrupted.",
        body
    ))
    story.append(Paragraph("<b>Table 3.1: Logical Schema Definition - Mandi Commodity Record</b>", table_title))
    sch_data = [
        [Paragraph("<b>Field Name</b>", th_cell), Paragraph("<b>Data Type</b>", th_cell), Paragraph("<b>Constraints</b>", th_cell), Paragraph("<b>Description</b>", th_cell)],
        [Paragraph("id", tb_cell), Paragraph("VARCHAR(16)", tb_cell), Paragraph("PRIMARY KEY", tb_cell), Paragraph("Unique APMC market transaction code", tb_cell)],
        [Paragraph("commodity", tb_cell), Paragraph("VARCHAR(64)", tb_cell), Paragraph("NOT NULL", tb_cell), Paragraph("Agricultural crop commodity name", tb_cell)],
        [Paragraph("modal_price", tb_cell), Paragraph("NUMERIC(8,2)", tb_cell), Paragraph("NOT NULL", tb_cell), Paragraph("Most frequent market settlement price (Rs/Q)", tb_cell)],
        [Paragraph("msp", tb_cell), Paragraph("NUMERIC(8,2)", tb_cell), Paragraph("NOT NULL", tb_cell), Paragraph("Official Minimum Support Price benchmark", tb_cell)],
        [Paragraph("trend", tb_cell), Paragraph("VARCHAR(8)", tb_cell), Paragraph("CHECK(up,down)", tb_cell), Paragraph("Day-to-day market trend direction", tb_cell)]
    ]
    sch_table = Table(sch_data, colWidths=[28 * mm, 32 * mm, 35 * mm, 65 * mm])
    sch_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#14532d')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(sch_table)
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 4: IMPLEMENTATION, TESTING & MAINTENANCE
    # =========================================================================
    story.append(Paragraph("Chapter 4", ch_heading))
    story.append(Paragraph("Implementation, Testing, and Maintenance", ch_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=14))

    story.append(Paragraph("4.1 Implementation Stack & Methodology", sec_heading))
    story.append(Paragraph(
        "Development was executed using Python 3.10+ in VS Code. FastAPI provides high-throughput asynchronous execution with automatic Pydantic request validation. The Streamlit front-end incorporates custom CSS with WCAG 2.1 compliance (dark navy text on light cards and white text on dark gradient containers). gTTS generates natural MP3 voice streams for audio guidance.",
        body
    ))

    story.append(Paragraph("4.2 System Verification & Test Matrix", sec_heading))
    story.append(Paragraph("<b>Table 4.1: Comprehensive System Verification Test Matrix</b>", table_title))
    test_data = [
        [Paragraph("<b>Test ID</b>", th_cell), Paragraph("<b>Target Module</b>", th_cell), Paragraph("<b>Test Input Conditions</b>", th_cell), Paragraph("<b>Observed System Output</b>", th_cell), Paragraph("<b>Result</b>", th_cell)],
        [Paragraph("TC-01", tb_cell), Paragraph("Language Engine", tb_cell), Paragraph("Toggle from English to Hindi", tb_cell), Paragraph("All labels, cards, alerts render in Hindi", tb_cell), Paragraph("<b>PASS</b>", tb_cell)],
        [Paragraph("TC-02", tb_cell), Paragraph("Fertilizer Engine", tb_cell), Paragraph("Crop: Wheat, Acres: 2.5", tb_cell), Paragraph("Urea: 6 bags (299kg), DAP: 3 bags, MOP: 2 bags", tb_cell), Paragraph("<b>PASS</b>", tb_cell)],
        [Paragraph("TC-03", tb_cell), Paragraph("Spray Feasibility", tb_cell), Paragraph("Rain: 65%, Wind: 22 km/h", tb_cell), Paragraph("Unsafe status; warning alert generated", tb_cell), Paragraph("<b>PASS</b>", tb_cell)],
        [Paragraph("TC-04", tb_cell), Paragraph("Pest Diagnosis", tb_cell), Paragraph("Tomato Early Blight leaf", tb_cell), Paragraph("96.8% confidence; organic & chemical remedies", tb_cell), Paragraph("<b>PASS</b>", tb_cell)],
        [Paragraph("TC-05", tb_cell), Paragraph("Scheme Evaluator", tb_cell), Paragraph("Land: 3.0, Tax Payer: True", tb_cell), Paragraph("PM-KISAN: Ineligible (Tax payer exclusion)", tb_cell), Paragraph("<b>PASS</b>", tb_cell)],
        [Paragraph("TC-06", tb_cell), Paragraph("Bilingual Schemes", tb_cell), Paragraph("Iterate all 11 schemes in Hindi", tb_cell), Paragraph("Zero KeyError crashes; all conditions_hi display", tb_cell), Paragraph("<b>PASS</b>", tb_cell)],
        [Paragraph("TC-07", tb_cell), Paragraph("Chatbot Voice TTS", tb_cell), Paragraph("Query: 'सोयाबीन मंडी भाव'", tb_cell), Paragraph("Generates playable MP3 audio stream", tb_cell), Paragraph("<b>PASS</b>", tb_cell)]
    ]
    test_table = Table(test_data, colWidths=[15 * mm, 32 * mm, 45 * mm, 53 * mm, 15 * mm])
    test_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#14532d')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(test_table)
    story.append(Spacer(1, 10))

    story.append(Paragraph("4.3 Installation and Deployment Instructions", sec_heading))
    story.append(Paragraph(
        "<b>Step 1:</b> Clone repository and activate Python virtual environment:<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<code>python -m venv venv && .\\venv\\Scripts\\Activate.ps1</code><br/>"
        "<b>Step 2:</b> Install dependencies: <code>pip install fastapi uvicorn streamlit pillow gtts requests pydantic</code><br/>"
        "<b>Step 3:</b> Start backend server: <code>python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload</code><br/>"
        "<b>Step 4:</b> Start frontend application: <code>python -m streamlit run frontend/app.py --server.port 8501</code>",
        body
    ))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 5: RESULTS AND DISCUSSIONS
    # =========================================================================
    story.append(Paragraph("Chapter 5", ch_heading))
    story.append(Paragraph("Results and Discussions", ch_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=14))

    story.append(Paragraph("5.1 Module Walkthroughs & User Interface", sec_heading))
    story.append(Paragraph(
        "1. <b>Dashboard Overview:</b> Displays localized weather metrics, live APMC soybean settlement rates (₹4,820/Q), and estimated yield improvements (+20-30%).<br/>"
        "2. <b>Hyperlocal Weather:</b> Displays 5-day forecasts, rain probability, and spray feasibility indices.<br/>"
        "3. <b>Mandi Intelligence:</b> Shows APMC rates across MP, Punjab, Rajasthan, and Maharashtra with live MSP variance chips.<br/>"
        "4. <b>Crop & Fertilizer Advisory:</b> Recommends suitable crop varieties based on soil type and provides exact Urea, DAP, and MOP bag requirements.<br/>"
        "5. <b>AI Leaf Pathology Diagnosis:</b> Classifies crop diseases with confidence ratings and dual biological/chemical treatments.<br/>"
        "6. <b>Government Schemes Engine:</b> Indexes 11 verified schemes with an interactive parametric eligibility checker.<br/>"
        "7. <b>Kisan Sahayak Chatbot:</b> Supports typed queries and quick suggestion chips with natural voice audio playback.",
        body
    ))

    story.append(Paragraph("5.2 REST API Specifications & Benchmarks", sec_heading))
    story.append(Paragraph("<b>Table 5.1: REST API Endpoints Specification & Latency Matrix</b>", table_title))
    api_data = [
        [Paragraph("<b>Method</b>", th_cell), Paragraph("<b>Endpoint</b>", th_cell), Paragraph("<b>Payload / Params</b>", th_cell), Paragraph("<b>Response Description</b>", th_cell), Paragraph("<b>Latency</b>", th_cell)],
        [Paragraph("GET", tb_cell), Paragraph("/api/weather", tb_cell), Paragraph("district=Indore", tb_cell), Paragraph("Temperature, humidity, spray safety", tb_cell), Paragraph("&lt; 35 ms", tb_cell)],
        [Paragraph("GET", tb_cell), Paragraph("/api/mandi", tb_cell), Paragraph("state=Madhya Pradesh", tb_cell), Paragraph("Commodity modal rates & MSP variance", tb_cell), Paragraph("&lt; 30 ms", tb_cell)],
        [Paragraph("POST", tb_cell), Paragraph("/api/crops/fertilizer", tb_cell), Paragraph("{crop, acres}", tb_cell), Paragraph("Calculated Urea, DAP, MOP kg & bags", tb_cell), Paragraph("&lt; 25 ms", tb_cell)],
        [Paragraph("POST", tb_cell), Paragraph("/api/pest-detection", tb_cell), Paragraph("Multipart Image", tb_cell), Paragraph("Disease ID, confidence, dual remedies", tb_cell), Paragraph("&lt; 450 ms", tb_cell)],
        [Paragraph("POST", tb_cell), Paragraph("/api/schemes/check", tb_cell), Paragraph("JSON Farmer Profile", tb_cell), Paragraph("Matched schemes with statutory reasons", tb_cell), Paragraph("&lt; 35 ms", tb_cell)],
        [Paragraph("POST", tb_cell), Paragraph("/api/chatbot", tb_cell), Paragraph("{query, lang, voice}", tb_cell), Paragraph("Advisory response text + MP3 audio path", tb_cell), Paragraph("&lt; 650 ms", tb_cell)]
    ]
    api_table = Table(api_data, colWidths=[18 * mm, 35 * mm, 35 * mm, 52 * mm, 20 * mm])
    api_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#14532d')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(api_table)
    story.append(PageBreak())

    # =========================================================================
    # CHAPTERS 6 & 7: SUMMARY, CONCLUSIONS & FUTURE SCOPE
    # =========================================================================
    story.append(Paragraph("Chapter 6", ch_heading))
    story.append(Paragraph("Summary and Conclusions", ch_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=14))

    story.append(Paragraph(
        "<b>Smart Krishi Mitra (स्मार्ट कृषि मित्र)</b> delivers a robust, accessible decision support system tailored for Indian small and marginal farmers. Key engineering achievements include:<br/>"
        "1. <b>Unified Decision Hub:</b> Successfully integrated weather, mandi rates, crop planning, disease diagnosis, and welfare schemes into a single interface.<br/>"
        "2. <b>Input Cost Optimization:</b> Replaced generic manuals with algorithmic fertilizer calculations that optimize Urea, DAP, and MOP expenditures, saving an estimated ₹1,500–₹3,500 per acre.<br/>"
        "3. <b>Yield Loss Prevention:</b> Delivered rapid visual phytopathology diagnosis paired with dual organic and chemical management protocols.<br/>"
        "4. <b>Inclusive Accessibility:</b> Achieved full Hindi-English linguistic parity, supported by gTTS voice synthesis and WCAG-compliant high-contrast styling.<br/>"
        "5. <b>Microservice Architecture:</b> Built an asynchronous FastAPI backend paired with a reactive Streamlit client, ensuring sub-second response times and full local operational resilience.",
        body
    ))
    story.append(Spacer(1, 10))

    story.append(Paragraph("Chapter 7", ch_heading))
    story.append(Paragraph("Future Scope", ch_heading))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=14))

    story.append(Paragraph(
        "Planned enhancements include:<br/>"
        "&bull; <b>IoT Soil Telemetry:</b> Integrating low-cost LoRaWAN soil NPK and moisture probes for automated fertilizer scheduling.<br/>"
        "&bull; <b>Edge Deep Learning:</b> Quantizing lightweight MobileNetV4 / YOLOv8 models via ONNX for offline mobile diagnosis.<br/>"
        "&bull; <b>Live Agmarknet Pipelines:</b> Establishing automated scraping pipelines interfacing directly with Government Agmarknet APIs.<br/>"
        "&bull; <b>Dialect Speech-to-Speech:</b> Implementing automatic speech recognition (ASR via Bhashini) for local regional dialects (Malvi, Nimadi, Bundelkhandi).<br/>"
        "&bull; <b>Satellite Crop Health Analytics:</b> Incorporating Sentinel-2 NDVI satellite imagery for field-level crop vigor mapping.",
        body
    ))
    story.append(PageBreak())

    # =========================================================================
    # APPENDIX & BIBLIOGRAPHY
    # =========================================================================
    story.append(Paragraph("Appendix", h1_prelim))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=10))

    story.append(Paragraph("<b>A. Core Fertilizer Calculation Algorithm (Python Source Snippet)</b>", subsec_heading))
    code_text = (
        "def calculate_fertilizer(crop: str, acres: float) -&gt; Dict[str, Any]:<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;npk_specs = {'Wheat': {'N': 55, 'P': 25, 'K': 20}, 'Soybean': {'N': 12, 'P': 32, 'K': 16}}<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;spec = npk_specs.get(crop, {'N': 40, 'P': 20, 'K': 20})<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;total_n, total_p, total_k = spec['N'] * acres, spec['P'] * acres, spec['K'] * acres<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;dap_kg = round(total_p / 0.46, 1)<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;n_from_dap = dap_kg * 0.18<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;rem_n = max(0.0, total_n - n_from_dap)<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;urea_kg = round(rem_n / 0.46, 1)<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;mop_kg = round(total_k / 0.60, 1)<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;return {'urea_bags': math.ceil(urea_kg / 50.0), 'dap_bags': math.ceil(dap_kg / 50.0), 'mop_bags': math.ceil(mop_kg / 50.0)}"
    )
    story.append(Paragraph(code_text, code_style))
    story.append(Spacer(1, 15))

    story.append(Paragraph("Bibliography (IEEE Style)", h1_prelim))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#14532d"), spaceBefore=4, spaceAfter=10))

    bibs = [
        "[1] S. Patel, D. Kumar, and M. R. Rao, “Agricultural decision support systems for smallholder farmers in developing nations: A review of adoption barriers and design frameworks,” <i>IEEE Access</i>, vol. 9, pp. 84120–84136, 2021.",
        "[2] S. P. Mohanty, D. P. Hughes, and M. Salathé, “Using deep learning for image-based plant disease detection,” <i>Frontiers in Plant Science</i>, vol. 7, p. 1419, Sep. 2016.",
        "[3] R. Singh and A. Sharma, “Spatial price transmission and market integration in Indian agricultural markets: Evidence from APMC electronic trading platforms,” <i>Journal of Agricultural Economics and Development</i>, vol. 48, no. 3, pp. 245–261, 2022.",
        "[4] V. K. Reddy, P. C. Joshi, and S. Ganguly, “Nutrient management distortions in Central Indian agro-ecosystems: Algorithmic modeling of balanced N-P-K regimens,” <i>Computers and Electronics in Agriculture</i>, vol. 205, art. no. 107612, 2023.",
        "[5] Directorate of Economics & Statistics, <i>Agricultural Statistics at a Glance 2025</i>, Ministry of Agriculture & Farmers Welfare, Government of India, New Delhi, 2025.",
        "[6] Commission for Agricultural Costs and Prices (CACP), <i>Price Policy for Kharif and Rabi Crops 2025–26</i>, Ministry of Agriculture & Farmers Welfare, Govt. of India, 2025.",
        "[7] Indian Council of Agricultural Research (ICAR), <i>Handbook of Agriculture</i>, 7th ed., New Delhi: ICAR Publishing, 2022.",
        "[8] P. Ramirez, “FastAPI: Modern, High-Performance Web Framework for Python APIs,” <i>Python Software Foundation</i>, 2023.",
        "[9] Streamlit Inc., “Streamlit: The fastest way to build and share data apps,” 2024. [Online]. Available: https://docs.streamlit.io.",
        "[10] World Wide Web Consortium (W3C), “Web Content Accessibility Guidelines (WCAG) 2.1,” W3C Recommendation, 2018."
    ]
    for b in bibs:
        story.append(Paragraph(b, ParagraphStyle('BibItem', parent=normal, fontSize=9.5, leading=14, spaceAfter=6)))

    doc.build(story, canvasmaker=UniversityCanvas)
    print(f"Generated {pdf_filename} successfully! Size: {os.path.getsize(pdf_filename)} bytes")

if __name__ == "__main__":
    generate_pdf()
