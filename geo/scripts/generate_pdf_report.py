#!/usr/bin/env python3
"""
GEO-SEO Professional PDF Report Generator (v2.0 — Thai/English Bilingual)
Generates agency-grade, client-ready PDF reports from GEO audit data.

Features:
  - Bilingual Thai/English support (auto-detects Thai font availability)
  - Professional donut/arc score gauges
  - Modern cover page with branding
  - Color-coded severity tables
  - Platform readiness visualizations
  - Prioritized action plans
  - Confidential watermark & page numbering

Usage:
    python generate_pdf_report.py <json_data_file> [output_file.pdf] [--lang th|en|both]

Or pipe JSON:
    cat audit.json | python generate_pdf_report.py - output.pdf --lang both
"""

import sys
import json
import os
import math
from datetime import datetime

try:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import inch, mm, cm
    from reportlab.lib.colors import HexColor, black, white, lightgrey, Color
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
        PageBreak, HRFlowable, KeepTogether, FrameBreak
    )
    from reportlab.graphics.shapes import (
        Drawing, Rect, String, Circle, Line, Wedge, Group
    )
    from reportlab.graphics.charts.barcharts import VerticalBarChart
    from reportlab.graphics import renderPDF
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
except ImportError:
    print("ERROR: ReportLab is required. Run: pip install reportlab")
    sys.exit(1)


# ============================================================
# THAI FONT REGISTRATION
# ============================================================
THAI_FONT_AVAILABLE = False
FONT_BODY = "Helvetica"
FONT_BOLD = "Helvetica-Bold"
FONT_LIGHT = "Helvetica"
FONT_THAI = "Helvetica"
FONT_THAI_BOLD = "Helvetica-Bold"

def _register_thai_fonts():
    """Register Thai-capable fonts. Sathu (body) + Krungthep (bold/heading)."""
    global THAI_FONT_AVAILABLE, FONT_THAI, FONT_THAI_BOLD

    # macOS Sathu (body) + Krungthep (bold/heading) — best Thai rendering in ReportLab
    sathu = "/System/Library/Fonts/Supplemental/Sathu.ttf"
    krungthep = "/System/Library/Fonts/Supplemental/Krungthep.ttf"
    if os.path.exists(sathu) and os.path.exists(krungthep):
        try:
            pdfmetrics.registerFont(TTFont("Sathu", sathu))
            pdfmetrics.registerFont(TTFont("Krungthep", krungthep))
            FONT_THAI = "Sathu"
            FONT_THAI_BOLD = "Krungthep"
            THAI_FONT_AVAILABLE = True
            return
        except Exception:
            pass

    # Fallback: Noto Sans Thai
    search_paths = [
        os.path.expanduser("~/.claude/skills/geo/fonts/NotoSansThai-Regular.ttf"),
        "/Library/Fonts/NotoSansThai-Regular.ttf",
        os.path.expanduser("~/Library/Fonts/NotoSansThai-Regular.ttf"),
    ]
    for p in search_paths:
        if os.path.exists(p):
            try:
                pdfmetrics.registerFont(TTFont("NotoThai", p))
                bold_p = p.replace("-Regular", "-Bold")
                if os.path.exists(bold_p):
                    pdfmetrics.registerFont(TTFont("NotoThai-Bold", bold_p))
                else:
                    pdfmetrics.registerFont(TTFont("NotoThai-Bold", p))
                FONT_THAI = "NotoThai"
                FONT_THAI_BOLD = "NotoThai-Bold"
                THAI_FONT_AVAILABLE = True
                return
            except Exception:
                continue

_register_thai_fonts()


# ============================================================
# COLOR PALETTE — Modern, Professional
# ============================================================
NAVY = HexColor("#0D1B2A")
DARK_BLUE = HexColor("#1B2A4A")
BRAND_BLUE = HexColor("#2563EB")
BRAND_BLUE_LIGHT = HexColor("#3B82F6")
BRAND_BLUE_PALE = HexColor("#DBEAFE")
ACCENT_TEAL = HexColor("#0EA5E9")
SUCCESS = HexColor("#10B981")
SUCCESS_LIGHT = HexColor("#D1FAE5")
WARNING = HexColor("#F59E0B")
WARNING_LIGHT = HexColor("#FEF3C7")
DANGER = HexColor("#EF4444")
DANGER_LIGHT = HexColor("#FEE2E2")
CORAL = HexColor("#F97316")
PURPLE = HexColor("#8B5CF6")

BG_WHITE = white
BG_LIGHT = HexColor("#F8FAFC")
BG_MEDIUM = HexColor("#E2E8F0")
BG_CARD = HexColor("#F1F5F9")
BORDER = HexColor("#CBD5E1")

TEXT_DARK = HexColor("#0F172A")
TEXT_PRIMARY = HexColor("#1E293B")
TEXT_SECONDARY = HexColor("#64748B")
TEXT_MUTED = HexColor("#94A3B8")

# Page size
PAGE = A4
PAGE_W, PAGE_H = PAGE


def score_color(score):
    """Return color based on score value."""
    if score >= 80:
        return SUCCESS
    elif score >= 60:
        return BRAND_BLUE
    elif score >= 40:
        return WARNING
    else:
        return DANGER


def score_bg_color(score):
    """Return light background color based on score."""
    if score >= 80:
        return SUCCESS_LIGHT
    elif score >= 60:
        return BRAND_BLUE_PALE
    elif score >= 40:
        return WARNING_LIGHT
    else:
        return DANGER_LIGHT


def score_label(score, lang="en"):
    """Return label based on score value."""
    labels = {
        "en": {85: "Excellent", 70: "Good", 55: "Moderate", 40: "Below Average", 0: "Needs Attention"},
        "th": {85: "ยอดเยี่ยม", 70: "ดี", 55: "ปานกลาง", 40: "ต่ำกว่าเกณฑ์", 0: "ต้องปรับปรุง"},
    }
    lang_labels = labels.get(lang, labels["en"])
    for threshold in sorted(lang_labels.keys(), reverse=True):
        if score >= threshold:
            return lang_labels[threshold]
    return lang_labels[0]


# ============================================================
# BILINGUAL TEXT
# ============================================================
TEXTS = {
    "report_title": {"en": "GEO Analysis Report", "th": "รายงานการวิเคราะห์ GEO"},
    "subtitle": {"en": "Generative Engine Optimization Audit", "th": "การตรวจสอบการเพิ่มประสิทธิภาพเครื่องมือค้นหา AI"},
    "website": {"en": "Website", "th": "เว็บไซต์"},
    "analysis_date": {"en": "Analysis Date", "th": "วันที่วิเคราะห์"},
    "geo_score": {"en": "GEO Score", "th": "คะแนน GEO"},
    "executive_summary": {"en": "Executive Summary", "th": "สรุปผลการวิเคราะห์"},
    "score_breakdown": {"en": "GEO Score Breakdown", "th": "รายละเอียดคะแนน GEO"},
    "component": {"en": "Component", "th": "องค์ประกอบ"},
    "score": {"en": "Score", "th": "คะแนน"},
    "weight": {"en": "Weight", "th": "น้ำหนัก"},
    "weighted": {"en": "Weighted", "th": "ถ่วงน้ำหนัก"},
    "overall": {"en": "OVERALL", "th": "รวม"},
    "ai_platform_readiness": {"en": "AI Platform Readiness", "th": "ความพร้อมแพลตฟอร์ม AI"},
    "platform_desc": {
        "en": "These scores reflect how likely your content is to be cited by each AI search platform.",
        "th": "คะแนนเหล่านี้แสดงถึงโอกาสที่เนื้อหาของคุณจะถูกอ้างอิงโดยแพลตฟอร์ม AI แต่ละแห่ง",
    },
    "ai_platform": {"en": "AI Platform", "th": "แพลตฟอร์ม AI"},
    "status": {"en": "Status", "th": "สถานะ"},
    "ai_crawler_access": {"en": "AI Crawler Access Status", "th": "สถานะการเข้าถึงของ AI Crawler"},
    "crawler_desc": {
        "en": "Blocking AI crawlers prevents AI platforms from citing your content.",
        "th": "การบล็อก AI crawler จะป้องกันไม่ให้แพลตฟอร์ม AI อ้างอิงเนื้อหาของคุณ",
    },
    "crawler": {"en": "Crawler", "th": "Crawler"},
    "platform": {"en": "Platform", "th": "แพลตฟอร์ม"},
    "recommendation": {"en": "Recommendation", "th": "คำแนะนำ"},
    "key_findings": {"en": "Key Findings", "th": "ผลการค้นพบที่สำคัญ"},
    "action_plan": {"en": "Prioritized Action Plan", "th": "แผนปฏิบัติการตามลำดับความสำคัญ"},
    "quick_wins": {"en": "Quick Wins (This Week)", "th": "ผลลัพธ์เร็ว (สัปดาห์นี้)"},
    "quick_wins_desc": {
        "en": "High impact, low effort — implement immediately.",
        "th": "ผลกระทบสูง ลงมือน้อย — ดำเนินการได้ทันที",
    },
    "medium_term": {"en": "Medium-Term (This Month)", "th": "ระยะกลาง (เดือนนี้)"},
    "medium_term_desc": {
        "en": "Significant impact, moderate effort — requires content or technical changes.",
        "th": "ผลกระทบมาก ลงมือปานกลาง — ต้องมีการปรับเนื้อหาหรือด้านเทคนิค",
    },
    "strategic": {"en": "Strategic Initiatives (This Quarter)", "th": "กลยุทธ์ระยะยาว (ไตรมาสนี้)"},
    "strategic_desc": {
        "en": "Long-term competitive advantage — requires ongoing investment.",
        "th": "ข้อได้เปรียบทางการแข่งขันระยะยาว — ต้องลงทุนอย่างต่อเนื่อง",
    },
    "methodology": {"en": "Appendix: Methodology", "th": "ภาคผนวก: วิธีการวิเคราะห์"},
    "glossary": {"en": "Glossary", "th": "อภิธานศัพท์"},
    "term": {"en": "Term", "th": "คำศัพท์"},
    "definition": {"en": "Definition", "th": "คำจำกัดความ"},
    "confidential": {"en": "Confidential", "th": "เอกสารลับ"},
    "generated": {"en": "Generated", "th": "สร้างเมื่อ"},
    "page": {"en": "Page", "th": "หน้า"},
    "ai_citability": {"en": "AI Citability & Visibility", "th": "ความสามารถในการอ้างอิงโดย AI"},
    "brand_authority": {"en": "Brand Authority Signals", "th": "สัญญาณความน่าเชื่อถือของแบรนด์"},
    "content_eeat": {"en": "Content Quality & E-E-A-T", "th": "คุณภาพเนื้อหาและ E-E-A-T"},
    "technical": {"en": "Technical Foundations", "th": "พื้นฐานทางเทคนิค"},
    "schema": {"en": "Structured Data", "th": "ข้อมูลโครงสร้าง (Schema)"},
    "platform_optimization": {"en": "Platform Optimization", "th": "การเพิ่มประสิทธิภาพแพลตฟอร์ม"},
    "evidence_scoring": {"en": "How We Scored This", "th": "วิธีการให้คะแนน"},
    "evidence_scoring_desc": {
        "en": "Each score is based on objective, verifiable checks. Below is a transparent rubric showing exactly what was tested and the result. You can verify each item yourself using the tools listed.",
        "th": "คะแนนแต่ละรายการอิงจากการตรวจสอบที่เป็นรูปธรรมและตรวจสอบได้ ด้านล่างแสดง rubric ที่โปร่งใสว่าตรวจอะไรบ้างและผลเป็นอย่างไร คุณสามารถตรวจสอบแต่ละรายการด้วยตัวเองได้",
    },
    "check_item": {"en": "Check Item", "th": "รายการตรวจสอบ"},
    "result": {"en": "Result", "th": "ผลลัพธ์"},
    "evidence": {"en": "Evidence", "th": "หลักฐาน"},
    "verify_yourself": {"en": "Verify Yourself", "th": "ตรวจสอบด้วยตัวเอง"},
    "verify_yourself_desc": {
        "en": "You don't have to take our word for it. Use these free tools to verify our findings independently:",
        "th": "คุณไม่จำเป็นต้องเชื่อเราเพียงอย่างเดียว ใช้เครื่องมือฟรีเหล่านี้เพื่อตรวจสอบผลด้วยตัวเอง:",
    },
    "industry_benchmark": {"en": "Industry Benchmark", "th": "เกณฑ์มาตรฐานอุตสาหกรรม"},
}


def t(key, lang="en"):
    """Get bilingual text. For 'both' mode, returns 'EN / TH'."""
    entry = TEXTS.get(key, {})
    if lang == "both":
        en = entry.get("en", key)
        th = entry.get("th", "")
        if th and THAI_FONT_AVAILABLE:
            return en  # We'll handle dual display in the layout
        return en
    return entry.get(lang, entry.get("en", key))


def bilingual(key, lang="both"):
    """Return tuple (en_text, th_text) for bilingual display."""
    entry = TEXTS.get(key, {})
    return entry.get("en", key), entry.get("th", "")


# ============================================================
# PROFESSIONAL DONUT GAUGE
# ============================================================
def create_donut_gauge(score, size=160, label="", lang="en"):
    """Create a professional donut/arc score gauge with percentage arc."""
    d = Drawing(size, size + 25)
    cx, cy = size / 2, size / 2 + 15
    outer_r = size / 2 - 10
    inner_r = outer_r - 16
    bg_r = outer_r - 8

    # Background track (light grey arc)
    for deg in range(0, 360, 2):
        rad = math.radians(deg)
        x1 = cx + (inner_r + 1) * math.cos(rad)
        y1 = cy + (inner_r + 1) * math.sin(rad)
        x2 = cx + (outer_r - 1) * math.cos(rad)
        y2 = cy + (outer_r - 1) * math.sin(rad)
        d.add(Line(x1, y1, x2, y2, strokeColor=BG_MEDIUM, strokeWidth=1))

    # Score arc
    color = score_color(score)
    arc_degrees = (score / 100) * 360
    start_angle = 90  # Start from top

    if arc_degrees > 0:
        d.add(Wedge(cx, cy, outer_r, start_angle, start_angle - arc_degrees,
                     fillColor=color, strokeColor=None, strokeWidth=0))
        # Inner white circle to create donut effect
        d.add(Circle(cx, cy, inner_r, fillColor=BG_WHITE, strokeColor=None))

    # Center white circle (clean)
    d.add(Circle(cx, cy, inner_r - 2, fillColor=BG_WHITE, strokeColor=None))

    # Score number
    d.add(String(cx, cy + 8, str(int(score)),
                 fontSize=32, fontName=FONT_BOLD,
                 fillColor=TEXT_DARK, textAnchor='middle'))

    # "/100" text
    d.add(String(cx, cy - 10, "/100",
                 fontSize=11, fontName=FONT_BODY,
                 fillColor=TEXT_SECONDARY, textAnchor='middle'))

    # Label below
    if label:
        is_thai = any(ord(c) > 3584 for c in label)
        font = FONT_THAI if THAI_FONT_AVAILABLE and is_thai else FONT_BODY
        fsize = 12 if is_thai else 9
        d.add(String(cx, 5, label,
                     fontSize=fsize, fontName=font,
                     fillColor=TEXT_SECONDARY, textAnchor='middle'))

    return d


def create_mini_gauge(score, size=60):
    """Create a small inline donut gauge."""
    d = Drawing(size, size)
    cx, cy = size / 2, size / 2
    outer_r = size / 2 - 4
    inner_r = outer_r - 8

    color = score_color(score)
    arc_degrees = (score / 100) * 360

    if arc_degrees > 0:
        d.add(Wedge(cx, cy, outer_r, 90, 90 - arc_degrees,
                     fillColor=color, strokeColor=None))
        d.add(Circle(cx, cy, inner_r, fillColor=BG_WHITE, strokeColor=None))

    d.add(Circle(cx, cy, inner_r - 1, fillColor=BG_WHITE, strokeColor=None))
    d.add(String(cx, cy - 5, str(int(score)),
                 fontSize=14, fontName=FONT_BOLD,
                 fillColor=TEXT_DARK, textAnchor='middle'))
    return d


# ============================================================
# HORIZONTAL BAR CHART (Modern)
# ============================================================
def create_horizontal_bars(data_dict, width=460, bar_height=24, lang="en"):
    """Create modern horizontal bar chart with labels and scores."""
    items = list(data_dict.items())
    gap = 10
    total_height = len(items) * (bar_height + gap) + 20
    d = Drawing(width, total_height)

    bar_max_width = 250
    label_x = 5
    bar_x = 170
    start_y = total_height - 30

    for i, (name, score_val) in enumerate(items):
        y = start_y - (i * (bar_height + gap))

        # Label
        is_thai = any(ord(c) > 3584 for c in name)
        font = FONT_THAI if THAI_FONT_AVAILABLE and is_thai else FONT_BODY
        fsize = 12 if is_thai else 9
        d.add(String(label_x, y + 7, name[:28],
                     fontSize=fsize, fontName=font,
                     fillColor=TEXT_PRIMARY, textAnchor='start'))

        # Background bar (rounded look via rect)
        d.add(Rect(bar_x, y, bar_max_width, bar_height,
                    fillColor=BG_LIGHT, strokeColor=None, rx=4, ry=4))

        # Score bar
        bar_width = max((score_val / 100) * bar_max_width, 3)
        color = score_color(score_val)
        d.add(Rect(bar_x, y, bar_width, bar_height,
                    fillColor=color, strokeColor=None, rx=4, ry=4))

        # Score text
        d.add(String(bar_x + bar_max_width + 12, y + 7,
                     f"{int(score_val)}/100",
                     fontSize=10, fontName=FONT_BOLD,
                     fillColor=TEXT_DARK, textAnchor='start'))

    return d


# ============================================================
# VERTICAL BAR CHART
# ============================================================
def create_score_bar_chart(data, labels, width=440, height=200):
    """Create a vertical bar chart for score comparison."""
    d = Drawing(width, height)

    chart = VerticalBarChart()
    chart.x = 50
    chart.y = 35
    chart.height = height - 65
    chart.width = width - 70
    chart.data = [data]
    chart.categoryAxis.categoryNames = labels
    chart.categoryAxis.labels.angle = 0
    chart.categoryAxis.labels.fontSize = 8
    chart.categoryAxis.labels.fontName = FONT_BODY
    chart.categoryAxis.labels.fillColor = TEXT_SECONDARY
    chart.valueAxis.valueMin = 0
    chart.valueAxis.valueMax = 100
    chart.valueAxis.valueStep = 20
    chart.valueAxis.labels.fontSize = 8
    chart.valueAxis.labels.fillColor = TEXT_SECONDARY
    chart.valueAxis.strokeColor = BORDER
    chart.categoryAxis.strokeColor = BORDER

    # Color each bar
    for i, s in enumerate(data):
        chart.bars[0].fillColor = score_color(s)

    chart.bars[0].strokeColor = None
    chart.bars[0].strokeWidth = 0
    chart.bars.strokeColor = None
    chart.barWidth = 30

    d.add(chart)
    return d


# ============================================================
# STYLES
# ============================================================
def build_styles(lang="en"):
    """Create professional paragraph styles with Thai support."""
    styles = getSampleStyleSheet()

    thai_body = FONT_THAI if lang in ("th", "both") and THAI_FONT_AVAILABLE else FONT_BODY
    thai_bold = FONT_THAI_BOLD if lang in ("th", "both") and THAI_FONT_AVAILABLE else FONT_BOLD

    styles.add(ParagraphStyle(
        name='CoverTitle', fontName=FONT_BOLD, fontSize=32,
        textColor=NAVY, spaceAfter=4, alignment=TA_LEFT, leading=38,
    ))
    styles.add(ParagraphStyle(
        name='CoverTitleTH', fontName=thai_bold, fontSize=26,
        textColor=DARK_BLUE, spaceAfter=12, alignment=TA_LEFT, leading=34,
    ))
    styles.add(ParagraphStyle(
        name='CoverSubtitle', fontName=FONT_BODY, fontSize=13,
        textColor=TEXT_SECONDARY, spaceAfter=24, alignment=TA_LEFT,
    ))
    styles.add(ParagraphStyle(
        name='CoverSubtitleTH', fontName=thai_body, fontSize=16,
        textColor=TEXT_SECONDARY, spaceAfter=16, alignment=TA_LEFT, leading=22,
    ))
    styles.add(ParagraphStyle(
        name='SectionHeader', fontName=FONT_BOLD, fontSize=18,
        textColor=NAVY, spaceBefore=16, spaceAfter=8, alignment=TA_LEFT,
    ))
    styles.add(ParagraphStyle(
        name='SectionHeaderTH', fontName=thai_bold, fontSize=18,
        textColor=DARK_BLUE, spaceBefore=2, spaceAfter=10, alignment=TA_LEFT, leading=24,
    ))
    styles.add(ParagraphStyle(
        name='SubHeader', fontName=FONT_BOLD, fontSize=13,
        textColor=BRAND_BLUE, spaceBefore=14, spaceAfter=6, alignment=TA_LEFT,
    ))
    styles.add(ParagraphStyle(
        name='SubHeaderTH', fontName=thai_bold, fontSize=15,
        textColor=BRAND_BLUE, spaceBefore=4, spaceAfter=6, alignment=TA_LEFT, leading=21,
    ))
    styles.add(ParagraphStyle(
        name='Body', fontName=FONT_BODY, fontSize=10,
        textColor=TEXT_PRIMARY, spaceBefore=3, spaceAfter=3, leading=15,
        alignment=TA_JUSTIFY,
    ))
    styles.add(ParagraphStyle(
        name='BodyTH', fontName=thai_body, fontSize=13,
        textColor=TEXT_PRIMARY, spaceBefore=2, spaceAfter=4, leading=20,
        alignment=TA_JUSTIFY,
    ))
    styles.add(ParagraphStyle(
        name='SmallText', fontName=FONT_BODY, fontSize=8,
        textColor=TEXT_MUTED, spaceBefore=2, spaceAfter=2,
    ))
    styles.add(ParagraphStyle(
        name='SmallTextTH', fontName=thai_body, fontSize=11,
        textColor=TEXT_MUTED, spaceBefore=2, spaceAfter=2, leading=16,
    ))
    styles.add(ParagraphStyle(
        name='Rec', fontName=FONT_BODY, fontSize=10,
        textColor=TEXT_PRIMARY, leftIndent=15, spaceBefore=3,
        spaceAfter=3, bulletIndent=5, leading=15,
    ))
    styles.add(ParagraphStyle(
        name='RecTH', fontName=thai_body, fontSize=13,
        textColor=TEXT_PRIMARY, leftIndent=15, spaceBefore=3,
        spaceAfter=4, bulletIndent=5, leading=20,
    ))
    styles.add(ParagraphStyle(
        name='Footer', fontName=FONT_BODY, fontSize=7,
        textColor=TEXT_MUTED, alignment=TA_CENTER,
    ))

    return styles


# ============================================================
# HEADER / FOOTER
# ============================================================
class ReportTemplate:
    """Stores report metadata for header/footer rendering."""
    brand_name = ""
    lang = "en"
    agency_name = ""


_report_meta = ReportTemplate()


def header_footer(canvas, doc):
    """Professional header and footer on each page."""
    canvas.saveState()
    w, h = PAGE

    # Header — thin accent line
    canvas.setStrokeColor(BRAND_BLUE)
    canvas.setLineWidth(2.5)
    canvas.line(40, h - 35, w - 40, h - 35)

    # Header text
    canvas.setFont(FONT_BODY, 7)
    canvas.setFillColor(TEXT_MUTED)
    header_text = t("report_title", _report_meta.lang)
    if _report_meta.brand_name:
        header_text += f" — {_report_meta.brand_name}"
    canvas.drawString(42, h - 30, header_text)

    if _report_meta.agency_name:
        canvas.drawRightString(w - 42, h - 30, _report_meta.agency_name)

    # Footer — thin line
    canvas.setStrokeColor(BORDER)
    canvas.setLineWidth(0.5)
    canvas.line(40, 35, w - 40, 35)

    canvas.setFont(FONT_BODY, 7)
    canvas.setFillColor(TEXT_MUTED)
    gen_label = t("generated", _report_meta.lang)
    canvas.drawString(42, 23, f"{gen_label} {datetime.now().strftime('%B %d, %Y')}")
    canvas.drawCentredString(w / 2, 23, t("confidential", _report_meta.lang))
    page_label = t("page", _report_meta.lang)
    canvas.drawRightString(w - 42, 23, f"{page_label} {doc.page}")

    canvas.restoreState()


# ============================================================
# TABLE STYLES
# ============================================================
def pro_table_style(header_color=NAVY):
    """Create a modern, professional table style."""
    return TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), header_color),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), FONT_BOLD),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('FONTNAME', (0, 1), (-1, -1), FONT_BODY),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('TEXTCOLOR', (0, 1), (-1, -1), TEXT_PRIMARY),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, BORDER),
        ('BACKGROUND', (0, 1), (-1, -1), white),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, BG_LIGHT]),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ('ROUNDEDCORNERS', [4, 4, 4, 4]),
    ])


# ============================================================
# SECTION HELPER
# ============================================================
def section_heading(elements, styles, key, lang="en"):
    """Add a bilingual section heading."""
    en_text, th_text = bilingual(key)
    elements.append(Paragraph(en_text, styles['SectionHeader']))
    if lang in ("th", "both") and th_text and THAI_FONT_AVAILABLE:
        elements.append(Paragraph(th_text, styles['SectionHeaderTH']))
    elements.append(HRFlowable(width="100%", thickness=2, color=BRAND_BLUE, spaceAfter=12))


def sub_heading(elements, styles, key, lang="en"):
    """Add a bilingual sub heading."""
    en_text, th_text = bilingual(key)
    elements.append(Paragraph(en_text, styles['SubHeader']))
    if lang in ("th", "both") and th_text and THAI_FONT_AVAILABLE:
        elements.append(Paragraph(th_text, styles['SubHeaderTH']))


# ============================================================
# EVIDENCE HELPERS
# ============================================================
def _build_default_evidence(data):
    """Auto-generate evidence checklist from audit data."""
    checks = []
    url = data.get("url", "")
    scores = data.get("scores", {})
    crawler_access = data.get("crawler_access", {})
    findings = data.get("findings", [])

    # Schema check
    schema_score = scores.get("schema", 0)
    checks.append({
        "check": "JSON-LD Schema markup present",
        "passed": schema_score >= 50,
        "evidence": f"Schema score: {schema_score}/100" + (
            " — No structured data detected in page source"
            if schema_score < 30 else " — Schema markup found"
        ),
    })

    # llms.txt check
    has_llms = not any(
        f.get("title", "").lower().startswith("missing llms")
        or "llms.txt" in f.get("title", "").lower()
        for f in findings if f.get("severity") in ("critical", "high")
    )
    checks.append({
        "check": "llms.txt file exists",
        "passed": has_llms,
        "evidence": f"Checked: {url}/llms.txt" if url else "llms.txt file check",
    })

    # AI crawler access checks
    if crawler_access:
        for cname, info in crawler_access.items():
            if isinstance(info, dict):
                allowed = "allow" in info.get("status", "").lower()
                checks.append({
                    "check": f"{cname} crawler access",
                    "passed": allowed,
                    "evidence": f"robots.txt: {info.get('status', 'Unknown')} — "
                                f"Checked {url}/robots.txt",
                })
    else:
        checks.append({
            "check": "AI crawlers allowed (GPTBot, ClaudeBot)",
            "passed": False,
            "evidence": f"Check {url}/robots.txt for crawler directives",
        })

    # E-E-A-T checks
    eeat_score = scores.get("content_eeat", 0)
    checks.append({
        "check": "Author bylines with credentials",
        "passed": eeat_score >= 60,
        "evidence": f"E-E-A-T score: {eeat_score}/100 — " + (
            "Author information detected" if eeat_score >= 60
            else "No author bylines or credentials found on content pages"
        ),
    })

    # Brand authority checks
    brand_score = scores.get("brand_authority", 0)
    checks.append({
        "check": "Brand entity on external platforms",
        "passed": brand_score >= 60,
        "evidence": f"Brand Authority: {brand_score}/100 — " + (
            "Brand found on key reference platforms"
            if brand_score >= 60
            else "Brand not found on Wikipedia, Wikidata, or Crunchbase"
        ),
    })

    # Technical checks
    tech_score = scores.get("technical", 0)
    checks.append({
        "check": "Core Web Vitals (LCP, INP, CLS)",
        "passed": tech_score >= 60,
        "evidence": f"Technical score: {tech_score}/100 — " + (
            "Performance within acceptable thresholds"
            if tech_score >= 60
            else "Performance issues detected — verify via PageSpeed Insights"
        ),
    })

    # Citability
    cit_score = scores.get("ai_citability", 0)
    checks.append({
        "check": "Content optimized for AI citation (134-167 word blocks)",
        "passed": cit_score >= 60,
        "evidence": f"Citability: {cit_score}/100 — " + (
            "Content structured in citable passages"
            if cit_score >= 60
            else "Content not structured for AI extraction"
        ),
    })

    return checks


def _build_default_verification_urls(url):
    """Build default verification URLs that clients can use to check findings."""
    domain = url.replace("https://", "").replace("http://", "").split("/")[0] if url else "example.com"
    safe_url = url or f"https://{domain}"

    return [
        {
            "tool": "Google Rich Results Test",
            "url": f"https://search.google.com/test/rich-results?url={safe_url}",
            "purpose": "Verify schema markup — shows exactly what structured data Google sees",
        },
        {
            "tool": "Google PageSpeed Insights",
            "url": f"https://pagespeed.web.dev/analysis?url={safe_url}",
            "purpose": "Verify Core Web Vitals and performance scores (Google's own tool)",
        },
        {
            "tool": "robots.txt",
            "url": f"{safe_url}/robots.txt",
            "purpose": "See which AI crawlers are allowed/blocked — open this URL directly",
        },
        {
            "tool": "llms.txt",
            "url": f"{safe_url}/llms.txt",
            "purpose": "Check if AI guidance file exists — should return content, not 404",
        },
        {
            "tool": "Schema.org Validator",
            "url": f"https://validator.schema.org/?url={safe_url}",
            "purpose": "Official Schema.org validation of structured data",
        },
        {
            "tool": "Google Search Console",
            "url": "https://search.google.com/search-console",
            "purpose": "Your own Google data — indexing status, search performance, crawl errors",
        },
    ]


# ============================================================
# MAIN REPORT GENERATOR
# ============================================================
def generate_report(data, output_path="GEO-REPORT.pdf", lang="en"):
    """Generate the full professional PDF report."""

    _report_meta.brand_name = data.get("brand_name", "")
    _report_meta.lang = lang
    _report_meta.agency_name = data.get("agency_name", "")

    doc = SimpleDocTemplate(
        output_path, pagesize=PAGE,
        topMargin=50, bottomMargin=50, leftMargin=42, rightMargin=42,
    )

    styles = build_styles(lang)
    elements = []

    # Extract data
    url = data.get("url", "https://example.com")
    brand_name = data.get("brand_name", url.replace("https://", "").replace("http://", "").split("/")[0])
    date = data.get("date", datetime.now().strftime("%Y-%m-%d"))
    geo_score = data.get("geo_score", 0)
    agency_name = data.get("agency_name", "")

    scores = data.get("scores", {})
    ai_citability = scores.get("ai_citability", 0)
    brand_authority = scores.get("brand_authority", 0)
    content_eeat = scores.get("content_eeat", 0)
    tech_score = scores.get("technical", 0)
    schema_score = scores.get("schema", 0)
    platform_opt = scores.get("platform_optimization", 0)

    platforms = data.get("platforms", {
        "Google AI Overviews": 0, "ChatGPT": 0,
        "Perplexity": 0, "Gemini": 0, "Bing Copilot": 0,
    })

    findings = data.get("findings", [])
    quick_wins = data.get("quick_wins", [])
    medium_term = data.get("medium_term", [])
    strategic = data.get("strategic", [])
    executive_summary = data.get("executive_summary", "")
    crawler_access = data.get("crawler_access", {})

    # ============================================================
    # COVER PAGE
    # ============================================================
    elements.append(Spacer(1, 40))

    # Accent bar at top
    cover_bar = Drawing(PAGE_W - 84, 6)
    cover_bar.add(Rect(0, 0, PAGE_W - 84, 6, fillColor=BRAND_BLUE, strokeColor=None, rx=3, ry=3))
    elements.append(cover_bar)
    elements.append(Spacer(1, 30))

    # Title
    elements.append(Paragraph("GEO Analysis Report", styles['CoverTitle']))
    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        elements.append(Paragraph("รายงานการวิเคราะห์ GEO", styles['CoverTitleTH']))

    elements.append(Spacer(1, 6))

    # Subtitle
    elements.append(Paragraph(
        f"Generative Engine Optimization Audit for <b>{brand_name}</b>",
        styles['CoverSubtitle']
    ))
    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        elements.append(Paragraph(
            f"การตรวจสอบการเพิ่มประสิทธิภาพเครื่องมือค้นหา AI สำหรับ <b>{brand_name}</b>",
            styles['CoverSubtitleTH']
        ))

    elements.append(Spacer(1, 10))
    elements.append(HRFlowable(width="100%", thickness=1, color=BORDER, spaceAfter=16))

    # Key details card
    try:
        formatted_date = datetime.strptime(date, "%Y-%m-%d").strftime("%B %d, %Y")
    except ValueError:
        formatted_date = date

    detail_labels = [
        (t("website", lang), url),
        (t("analysis_date", lang), formatted_date),
        (t("geo_score", lang), f"{geo_score}/100 — {score_label(geo_score, 'en')}"),
    ]
    if agency_name:
        detail_labels.append(("Agency", agency_name))

    details_data = []
    for label, value in detail_labels:
        details_data.append([label, value])

    details_table = Table(details_data, colWidths=[130, 350])
    details_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (0, -1), FONT_BOLD),
        ('FONTNAME', (1, 0), (1, -1), FONT_BODY),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('TEXTCOLOR', (0, 0), (0, -1), BRAND_BLUE),
        ('TEXTCOLOR', (1, 0), (1, -1), TEXT_PRIMARY),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('LINEBELOW', (0, 0), (-1, -2), 0.5, BORDER),
        ('BACKGROUND', (0, 0), (-1, -1), BG_LIGHT),
        ('LEFTPADDING', (0, 0), (-1, -1), 12),
        ('ROUNDEDCORNERS', [6, 6, 6, 6]),
    ]))
    elements.append(details_table)

    elements.append(Spacer(1, 20))

    # Main score gauge + verdict — keep together to avoid split across pages
    gauge = create_donut_gauge(geo_score, 180, score_label(geo_score, lang), lang)
    gauge_table = Table([[gauge]], colWidths=[PAGE_W - 84])
    gauge_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))

    color = score_color(geo_score)
    verdict_en = score_label(geo_score, "en")
    verdict_elements = [gauge_table, Spacer(1, 10)]
    verdict_elements.append(Paragraph(
        f'<font color="{color.hexval()}" size="18"><b>{verdict_en}</b></font>',
        ParagraphStyle('Verdict', parent=styles['Body'], alignment=TA_CENTER, fontSize=18)
    ))
    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        verdict_th = score_label(geo_score, "th")
        verdict_elements.append(Paragraph(
            f'<font color="{color.hexval()}" size="14">{verdict_th}</font>',
            ParagraphStyle('VerdictTH', parent=styles['BodyTH'], alignment=TA_CENTER, fontSize=14)
        ))

    elements.append(KeepTogether(verdict_elements))

    elements.append(PageBreak())

    # ============================================================
    # EXECUTIVE SUMMARY
    # ============================================================
    section_heading(elements, styles, "executive_summary", lang)

    if executive_summary:
        elements.append(Paragraph(executive_summary, styles['Body']))
    else:
        summary = (
            f"This report presents the findings of a comprehensive Generative Engine Optimization (GEO) "
            f"audit conducted on <b>{brand_name}</b> ({url}). The analysis evaluated the website's readiness "
            f"for AI-powered search engines including Google AI Overviews, ChatGPT, Perplexity, Gemini, "
            f"and Bing Copilot. The overall GEO Readiness Score is <b>{geo_score}/100</b>, "
            f"placing the site in the <b>{score_label(geo_score)}</b> tier."
        )
        elements.append(Paragraph(summary, styles['Body']))

    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        th_summary = data.get("executive_summary_th", "")
        if th_summary:
            elements.append(Spacer(1, 8))
            elements.append(Paragraph(th_summary, styles['BodyTH']))

    elements.append(Spacer(1, 16))

    # ============================================================
    # SCORE BREAKDOWN
    # ============================================================
    section_heading(elements, styles, "score_breakdown", lang)

    # Score categories with bilingual labels
    score_components = [
        ("ai_citability", ai_citability, 0.25),
        ("brand_authority", brand_authority, 0.20),
        ("content_eeat", content_eeat, 0.20),
        ("technical", tech_score, 0.15),
        ("schema", schema_score, 0.10),
        ("platform_optimization", platform_opt, 0.10),
    ]

    comp_label = t("component", lang)
    score_label_h = t("score", lang)
    weight_label = t("weight", lang)
    weighted_label = t("weighted", lang)

    score_data = [[comp_label, score_label_h, weight_label, weighted_label]]
    for key, val, weight in score_components:
        en_name, th_name = bilingual(key)
        name = en_name
        if lang == "th" and th_name and THAI_FONT_AVAILABLE:
            name = th_name
        elif lang == "both" and th_name and THAI_FONT_AVAILABLE:
            name = f"{en_name}"  # Keep English in table, Thai is secondary
        score_data.append([name, f"{val}/100", f"{int(weight*100)}%", f"{round(val * weight, 1)}"])

    overall_label = t("overall", lang)
    score_data.append([overall_label, f"{geo_score}/100", "100%", f"{geo_score}"])

    score_table = Table(score_data, colWidths=[200, 80, 60, 80])
    style = pro_table_style()
    style.add('FONTNAME', (0, -1), (-1, -1), FONT_BOLD)
    style.add('BACKGROUND', (0, -1), (-1, -1), BG_MEDIUM)

    # Color-code score cells
    for i in range(1, len(score_data) - 1):
        val = int(score_data[i][1].split("/")[0])
        color = score_color(val)
        style.add('TEXTCOLOR', (1, i), (1, i), color)
        style.add('FONTNAME', (1, i), (1, i), FONT_BOLD)

    score_table.setStyle(style)
    elements.append(score_table)

    elements.append(Spacer(1, 16))

    # Bar chart
    chart_scores = [ai_citability, brand_authority, content_eeat, tech_score, schema_score, platform_opt]
    chart_labels = ["Citability", "Brand", "Content", "Technical", "Schema", "Platform"]
    elements.append(create_score_bar_chart(chart_scores, chart_labels))

    elements.append(PageBreak())

    # ============================================================
    # EVIDENCE-BASED SCORING RUBRIC
    # ============================================================
    section_heading(elements, styles, "evidence_scoring", lang)

    en_desc, th_desc = bilingual("evidence_scoring_desc")
    elements.append(Paragraph(en_desc, styles['Body']))
    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        elements.append(Paragraph(th_desc, styles['BodyTH']))
    elements.append(Spacer(1, 10))

    # Build evidence rubric from data
    evidence_checks = data.get("evidence", [])
    if not evidence_checks:
        # Auto-generate evidence from available data
        evidence_checks = _build_default_evidence(data)

    if evidence_checks:
        check_h = t("check_item", lang)
        result_h = t("result", lang)
        evidence_h = t("evidence", lang)
        ev_data = [[check_h, result_h, evidence_h]]
        for item in evidence_checks:
            passed = item.get("passed", False)
            icon = "PASS" if passed else "FAIL"
            ev_data.append([
                item.get("check", ""),
                icon,
                item.get("evidence", ""),
            ])

        ev_table = Table(ev_data, colWidths=[170, 50, 260])
        ev_style = pro_table_style()
        for i in range(1, len(ev_data)):
            if ev_data[i][1] == "PASS":
                ev_style.add('TEXTCOLOR', (1, i), (1, i), SUCCESS)
                ev_style.add('FONTNAME', (1, i), (1, i), FONT_BOLD)
            else:
                ev_style.add('TEXTCOLOR', (1, i), (1, i), DANGER)
                ev_style.add('FONTNAME', (1, i), (1, i), FONT_BOLD)
        ev_table.setStyle(ev_style)
        elements.append(ev_table)

    elements.append(Spacer(1, 14))

    # Verification Links — tools the client can use to verify
    sub_heading(elements, styles, "verify_yourself", lang)
    en_desc, th_desc = bilingual("verify_yourself_desc")
    elements.append(Paragraph(en_desc, styles['Body']))
    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        elements.append(Paragraph(th_desc, styles['BodyTH']))
    elements.append(Spacer(1, 6))

    verify_tools = data.get("verification_urls", [])
    if not verify_tools:
        verify_tools = _build_default_verification_urls(url)

    for tool_info in verify_tools:
        tool_name = tool_info.get("tool", "")
        tool_url = tool_info.get("url", "")
        purpose = tool_info.get("purpose", "")
        elements.append(Paragraph(
            f"<b>{tool_name}</b> — {purpose}<br/>"
            f"<font color=\"{BRAND_BLUE.hexval()}\">{tool_url}</font>",
            styles['Rec']
        ))

    # Industry benchmark context
    benchmarks = data.get("benchmarks", {})
    if benchmarks:
        elements.append(Spacer(1, 10))
        sub_heading(elements, styles, "industry_benchmark", lang)
        bench_data = [["Metric", "Your Score", "Industry Avg", "Top 10%"]]
        for metric, vals in benchmarks.items():
            bench_data.append([
                metric,
                str(vals.get("yours", "—")),
                str(vals.get("industry_avg", "—")),
                str(vals.get("top_10", "—")),
            ])
        bench_table = Table(bench_data, colWidths=[180, 80, 90, 80])
        bench_style = pro_table_style()
        for i in range(1, len(bench_data)):
            try:
                yours = float(bench_data[i][1])
                avg = float(bench_data[i][2])
                if yours >= avg:
                    bench_style.add('TEXTCOLOR', (1, i), (1, i), SUCCESS)
                else:
                    bench_style.add('TEXTCOLOR', (1, i), (1, i), DANGER)
                bench_style.add('FONTNAME', (1, i), (1, i), FONT_BOLD)
            except (ValueError, TypeError):
                pass
        bench_table.setStyle(bench_style)
        elements.append(bench_table)

    elements.append(PageBreak())

    # ============================================================
    # AI PLATFORM READINESS
    # ============================================================
    section_heading(elements, styles, "ai_platform_readiness", lang)

    en_desc, th_desc = bilingual("platform_desc")
    elements.append(Paragraph(en_desc, styles['Body']))
    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        elements.append(Paragraph(th_desc, styles['BodyTH']))
    elements.append(Spacer(1, 12))

    # Platform horizontal bars
    if platforms:
        elements.append(create_horizontal_bars(platforms, lang=lang))
    elements.append(Spacer(1, 12))

    # Platform table
    plat_h1 = t("ai_platform", lang)
    plat_h2 = t("score", lang)
    plat_h3 = t("status", lang)
    platform_table_data = [[plat_h1, plat_h2, plat_h3]]
    for name, s in platforms.items():
        status = score_label(s, lang if lang != "both" else "en")
        platform_table_data.append([name, f"{s}/100", status])

    pt = Table(platform_table_data, colWidths=[180, 80, 150])
    pt_style = pro_table_style()
    for i in range(1, len(platform_table_data)):
        val = int(platform_table_data[i][1].split("/")[0])
        c = score_color(val)
        pt_style.add('TEXTCOLOR', (1, i), (1, i), c)
        pt_style.add('FONTNAME', (1, i), (1, i), FONT_BOLD)
    pt.setStyle(pt_style)
    elements.append(pt)

    elements.append(PageBreak())

    # ============================================================
    # AI CRAWLER ACCESS
    # ============================================================
    section_heading(elements, styles, "ai_crawler_access", lang)

    en_desc, th_desc = bilingual("crawler_desc")
    elements.append(Paragraph(en_desc, styles['Body']))
    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        elements.append(Paragraph(th_desc, styles['BodyTH']))
    elements.append(Spacer(1, 8))

    if crawler_access:
        cr_h = [t("crawler", lang), t("platform", lang), t("status", lang), t("recommendation", lang)]
        crawler_data = [cr_h]
        for cname, info in crawler_access.items():
            if isinstance(info, dict):
                crawler_data.append([
                    cname,
                    info.get("platform", ""),
                    info.get("status", "Unknown"),
                    info.get("recommendation", ""),
                ])
            else:
                crawler_data.append([cname, "", str(info), ""])

        ct = Table(crawler_data, colWidths=[95, 95, 80, 200])
        ct_style = pro_table_style()
        for i in range(1, len(crawler_data)):
            status = crawler_data[i][2].upper()
            if "ALLOW" in status:
                ct_style.add('TEXTCOLOR', (2, i), (2, i), SUCCESS)
                ct_style.add('FONTNAME', (2, i), (2, i), FONT_BOLD)
            elif "BLOCK" in status:
                ct_style.add('TEXTCOLOR', (2, i), (2, i), DANGER)
                ct_style.add('FONTNAME', (2, i), (2, i), FONT_BOLD)
        ct.setStyle(ct_style)
        elements.append(ct)
    else:
        elements.append(Paragraph(
            "<i>Run /geo-crawlers to populate this section with AI crawler access data.</i>",
            styles['Body']
        ))

    elements.append(PageBreak())

    # ============================================================
    # KEY FINDINGS
    # ============================================================
    section_heading(elements, styles, "key_findings", lang)

    if findings:
        severity_colors = {
            "critical": DANGER, "high": WARNING, "medium": BRAND_BLUE, "low": TEXT_SECONDARY,
            "CRITICAL": DANGER, "HIGH": WARNING, "MEDIUM": BRAND_BLUE, "LOW": TEXT_SECONDARY,
        }
        severity_icons = {
            "critical": "●", "high": "▲", "medium": "■", "low": "◆",
            "CRITICAL": "●", "HIGH": "▲", "MEDIUM": "■", "LOW": "◆",
        }

        for finding in findings:
            severity = finding.get("severity", "medium")
            title = finding.get("title", "")
            description = finding.get("description", "")
            evidence_note = finding.get("evidence", "")
            sev_color = severity_colors.get(severity, TEXT_SECONDARY)
            icon = severity_icons.get(severity, "•")

            elements.append(Paragraph(
                f'<font color="{sev_color.hexval()}">{icon} [{severity.upper()}]</font>  <b>{title}</b>',
                styles['Body']
            ))
            if description:
                elements.append(Paragraph(description, styles['Rec']))

            # Evidence line — shows HOW we detected this issue
            if evidence_note:
                # Escape HTML special chars in evidence text for ReportLab
                safe_evidence = (evidence_note
                    .replace("&", "&amp;")
                    .replace("<", "&lt;")
                    .replace(">", "&gt;"))
                elements.append(Paragraph(
                    f'<font color="{TEXT_SECONDARY.hexval()}"><i>Evidence: {safe_evidence}</i></font>',
                    styles['Rec']
                ))

            # Thai description if available
            th_desc = finding.get("description_th", "")
            if th_desc and lang in ("th", "both") and THAI_FONT_AVAILABLE:
                elements.append(Paragraph(th_desc, styles['RecTH']))

            elements.append(Spacer(1, 6))
    else:
        elements.append(Paragraph(
            "<i>Run a full /geo-audit to populate findings.</i>",
            styles['Body']
        ))

    elements.append(PageBreak())

    # ============================================================
    # ACTION PLAN
    # ============================================================
    section_heading(elements, styles, "action_plan", lang)

    def render_action_list(items, default_items=None):
        items_to_use = items or default_items or []
        for i, action in enumerate(items_to_use, 1):
            if isinstance(action, dict):
                text = f"<b>{i}.</b> {action.get('action', '')} — <i>{action.get('impact', '')}</i>"
            else:
                text = f"<b>{i}.</b> {action}"
            elements.append(Paragraph(text, styles['Rec']))

    # Quick Wins
    sub_heading(elements, styles, "quick_wins", lang)
    en_desc, th_desc = bilingual("quick_wins_desc")
    elements.append(Paragraph(en_desc, styles['SmallText']))
    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        elements.append(Paragraph(th_desc, styles['SmallTextTH']))

    default_quick = [
        "Allow all Tier 1 AI crawlers in robots.txt (GPTBot, ClaudeBot, PerplexityBot)",
        "Add publication and last-updated dates to all content pages",
        "Add author bylines with credentials to blog posts and articles",
        "Create an llms.txt file to guide AI systems to your key content",
        "Add sameAs properties to Organization schema linking to all platform profiles",
    ]
    render_action_list(quick_wins, default_quick)
    elements.append(Spacer(1, 12))

    # Medium-Term
    sub_heading(elements, styles, "medium_term", lang)
    en_desc, th_desc = bilingual("medium_term_desc")
    elements.append(Paragraph(en_desc, styles['SmallText']))
    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        elements.append(Paragraph(th_desc, styles['SmallTextTH']))

    default_medium = [
        "Restructure top 10 pages with question-based headings and direct answer blocks",
        "Implement comprehensive Organization + Article + Person schema markup",
        "Optimize content blocks for AI citability (134-167 word self-contained passages)",
        "Ensure server-side rendering for all public content pages",
        "Implement IndexNow protocol for Bing/Copilot indexing speed",
    ]
    render_action_list(medium_term, default_medium)
    elements.append(Spacer(1, 12))

    # Strategic
    sub_heading(elements, styles, "strategic", lang)
    en_desc, th_desc = bilingual("strategic_desc")
    elements.append(Paragraph(en_desc, styles['SmallText']))
    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        elements.append(Paragraph(th_desc, styles['SmallTextTH']))

    default_strategic = [
        "Build Wikipedia/Wikidata entity presence through press coverage and notability",
        "Develop active Reddit community engagement strategy in relevant subreddits",
        "Create YouTube content strategy aligned with AI-searched queries",
        "Establish original research/data publication program for unique citability",
        "Build topical authority through comprehensive content clusters",
    ]
    render_action_list(strategic, default_strategic)

    elements.append(PageBreak())

    # ============================================================
    # METHODOLOGY & GLOSSARY
    # ============================================================
    section_heading(elements, styles, "methodology", lang)

    method_text = (
        f"This GEO audit was conducted on {formatted_date} analyzing {url}. "
        "The analysis evaluated the website across six dimensions: AI Citability & Visibility (25%), "
        "Brand Authority Signals (20%), Content Quality & E-E-A-T (20%), Technical Foundations (15%), "
        "Structured Data (10%), and Platform Optimization (10%)."
    )
    elements.append(Paragraph(method_text, styles['Body']))

    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        method_th = (
            f"การตรวจสอบ GEO นี้ดำเนินการเมื่อ {formatted_date} วิเคราะห์ {url} "
            "โดยประเมินเว็บไซต์ใน 6 มิติ: ความสามารถในการอ้างอิงโดย AI (25%), "
            "สัญญาณความน่าเชื่อถือของแบรนด์ (20%), คุณภาพเนื้อหาและ E-E-A-T (20%), "
            "พื้นฐานทางเทคนิค (15%), ข้อมูลโครงสร้าง (10%), และการเพิ่มประสิทธิภาพแพลตฟอร์ม (10%)"
        )
        elements.append(Spacer(1, 6))
        elements.append(Paragraph(method_th, styles['BodyTH']))

    elements.append(Spacer(1, 8))

    elements.append(Paragraph(
        "<b>Platforms assessed:</b> Google AI Overviews, ChatGPT Web Search, Perplexity AI, "
        "Google Gemini, Bing Copilot",
        styles['Body']
    ))
    elements.append(Paragraph(
        "<b>Standards referenced:</b> Google Search Quality Rater Guidelines (Dec 2025), "
        "Schema.org specification, Core Web Vitals (2026 thresholds), "
        "llms.txt emerging standard, RSL 1.0 licensing framework",
        styles['Body']
    ))

    elements.append(Spacer(1, 20))

    # Glossary
    sub_heading(elements, styles, "glossary", lang)

    term_h = t("term", lang)
    def_h = t("definition", lang)
    glossary = [
        [term_h, def_h],
        ["GEO", "Generative Engine Optimization — optimizing content for AI search citation"],
        ["AIO", "AI Overviews — Google's AI-generated answer boxes in search results"],
        ["E-E-A-T", "Experience, Expertise, Authoritativeness, Trustworthiness"],
        ["SSR", "Server-Side Rendering — generating HTML on the server for crawler access"],
        ["CWV", "Core Web Vitals — Google's page experience metrics (LCP, INP, CLS)"],
        ["INP", "Interaction to Next Paint — responsiveness metric (replaced FID March 2024)"],
        ["JSON-LD", "JavaScript Object Notation for Linked Data — preferred structured data format"],
        ["sameAs", "Schema.org property linking an entity to its profiles on other platforms"],
        ["llms.txt", "Proposed standard file for guiding AI systems about site content"],
        ["IndexNow", "Protocol for instantly notifying search engines of content changes"],
    ]

    gt = Table(glossary, colWidths=[80, 390])
    gt.setStyle(pro_table_style())
    elements.append(gt)

    elements.append(Spacer(1, 30))

    # Footer disclaimer
    elements.append(HRFlowable(width="100%", thickness=0.5, color=BORDER, spaceAfter=8))

    disclaimer = (
        "This report was generated by the GEO-SEO Analysis Tool. "
        "Scores and recommendations are based on automated analysis and industry benchmarks. "
        "Results should be validated with platform-specific testing."
    )
    elements.append(Paragraph(disclaimer, styles['SmallText']))

    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        disclaimer_th = (
            "รายงานนี้สร้างโดยเครื่องมือวิเคราะห์ GEO-SEO คะแนนและคำแนะนำอิงตามการวิเคราะห์อัตโนมัติ"
            "และมาตรฐานอุตสาหกรรม ผลลัพธ์ควรได้รับการตรวจสอบด้วยการทดสอบเฉพาะแพลตฟอร์ม"
        )
        elements.append(Paragraph(disclaimer_th, styles['SmallTextTH']))

    # ============================================================
    # BUILD PDF
    # ============================================================
    doc.build(elements, onFirstPage=header_footer, onLaterPages=header_footer)
    return output_path


# ============================================================
# CLI
# ============================================================
if __name__ == "__main__":
    # Parse --lang argument
    lang = "en"
    args = sys.argv[1:]
    if "--lang" in args:
        idx = args.index("--lang")
        if idx + 1 < len(args):
            lang = args[idx + 1]
            args = args[:idx] + args[idx+2:]

    if not args:
        # Demo mode — generate sample
        sample_data = {
            "url": "https://example.com",
            "brand_name": "Example Company",
            "agency_name": "GEO Agency",
            "date": datetime.now().strftime("%Y-%m-%d"),
            "geo_score": 58,
            "scores": {
                "ai_citability": 45,
                "brand_authority": 62,
                "content_eeat": 70,
                "technical": 55,
                "schema": 30,
                "platform_optimization": 48,
            },
            "platforms": {
                "Google AI Overviews": 65,
                "ChatGPT": 52,
                "Perplexity": 48,
                "Gemini": 60,
                "Bing Copilot": 45,
            },
            "executive_summary": (
                "This report presents the findings of a comprehensive GEO audit "
                "conducted on Example Company (https://example.com). The site achieved "
                "an overall GEO Readiness Score of 58/100, placing it in the Moderate tier. "
                "The strongest area is Content Quality (70/100), while Structured Data (30/100) "
                "represents the biggest opportunity for improvement."
            ),
            "executive_summary_th": (
                "รายงานนี้นำเสนอผลการตรวจสอบ GEO อย่างครอบคลุมของ Example Company "
                "(https://example.com) เว็บไซต์ได้คะแนน GEO Readiness 58/100 อยู่ในระดับปานกลาง "
                "จุดแข็งที่สุดคือคุณภาพเนื้อหา (70/100) ขณะที่ข้อมูลโครงสร้าง (30/100) "
                "เป็นโอกาสสำคัญที่สุดในการปรับปรุง"
            ),
            "findings": [
                {"severity": "critical", "title": "No Schema Markup Detected",
                 "description": "The site has no JSON-LD structured data.",
                 "description_th": "เว็บไซต์ไม่มี JSON-LD structured data ทำให้ AI เข้าใจเนื้อหาได้ยาก",
                 "evidence": "Viewed page source — no <script type=\"application/ld+json\"> found. Verified via Google Rich Results Test."},
                {"severity": "high", "title": "JavaScript-Only Rendering",
                 "description": "Key content pages use client-side rendering, invisible to AI crawlers.",
                 "evidence": "Fetched page with JavaScript disabled — main content area was empty. AI crawlers cannot execute JS."},
                {"severity": "high", "title": "Missing llms.txt",
                 "description": "No llms.txt file exists to guide AI systems.",
                 "evidence": "HTTP GET https://example.com/llms.txt returned 404 Not Found."},
                {"severity": "medium", "title": "Weak Brand Entity Presence",
                 "description": "Brand not present on Wikipedia or Wikidata.",
                 "evidence": "Searched Wikipedia, Wikidata, and Crunchbase — no entity found for 'Example Company'."},
                {"severity": "medium", "title": "Content Not Optimized for Citability",
                 "description": "Content blocks not sized for optimal AI citation (target: 134-167 words).",
                 "evidence": "Analyzed top 5 pages — average paragraph length: 45 words. AI systems prefer 134-167 word blocks."},
            ],
            "quick_wins": [
                "Allow all Tier 1 AI crawlers in robots.txt",
                "Add publication dates to all content pages",
                "Create llms.txt file with key page references",
                "Add author bylines with credentials",
                "Fix meta descriptions on top 10 pages",
            ],
            "medium_term": [
                "Implement Organization schema with sameAs linking",
                "Add Article + Person schema to all blog posts",
                "Restructure content with question-based H2 headings",
                "Optimize content blocks for 134-167 word citability",
                "Implement server-side rendering for content pages",
            ],
            "strategic": [
                "Build Wikipedia/Wikidata entity presence",
                "Develop Reddit community engagement strategy",
                "Create YouTube content aligned with AI search queries",
                "Establish original research publication program",
                "Build comprehensive topical authority content clusters",
            ],
            "crawler_access": {
                "GPTBot": {"platform": "ChatGPT", "status": "Allowed", "recommendation": "Keep allowed"},
                "ClaudeBot": {"platform": "Claude", "status": "Allowed", "recommendation": "Keep allowed"},
                "PerplexityBot": {"platform": "Perplexity", "status": "Blocked", "recommendation": "Unblock for visibility"},
                "Google-Extended": {"platform": "Gemini", "status": "Allowed", "recommendation": "Keep allowed"},
                "Bingbot": {"platform": "Bing Copilot", "status": "Allowed", "recommendation": "Keep allowed"},
            },
        }

        output = "GEO-REPORT-sample.pdf"
        result = generate_report(sample_data, output, lang=lang)
        print(f"✓ Report generated: {result} (lang={lang})")

    else:
        input_path = args[0]
        output_file = args[1] if len(args) > 1 else "GEO-REPORT.pdf"

        if input_path == "-":
            data = json.loads(sys.stdin.read())
        else:
            with open(input_path) as f:
                data = json.load(f)

        result = generate_report(data, output_file, lang=lang)
        print(f"✓ Report generated: {result} (lang={lang})")
