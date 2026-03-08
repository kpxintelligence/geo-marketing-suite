#!/usr/bin/env python3
"""
Marketing Report PDF Generator v2.0 — Thai/English Bilingual
Generates professional, agency-grade PDF marketing reports.

Features:
  - Bilingual Thai/English support
  - Professional donut score gauges
  - Modern horizontal bar charts
  - Color-coded severity tables
  - Competitor comparison matrix
  - Prioritized action plans

Usage:
    python generate_pdf_report.py <json_data_file> [output_file.pdf] [--lang th|en|both]
"""

import sys
import json
import os
import math
from datetime import datetime

try:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import inch, mm, cm
    from reportlab.lib.colors import HexColor, white, black, lightgrey
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
        PageBreak, HRFlowable, KeepTogether
    )
    from reportlab.graphics.shapes import (
        Drawing, Rect, String, Circle, Line, Wedge
    )
    from reportlab.graphics.charts.barcharts import VerticalBarChart
    from reportlab.graphics import renderPDF
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
except ImportError:
    print("Error: reportlab is required. Install with: pip install reportlab")
    sys.exit(1)


# ============================================================
# THAI FONT REGISTRATION
# ============================================================
THAI_FONT_AVAILABLE = False
FONT_BODY = "Helvetica"
FONT_BOLD = "Helvetica-Bold"
FONT_THAI = "Helvetica"
FONT_THAI_BOLD = "Helvetica-Bold"


def _register_thai_fonts():
    """Register Thai fonts. Sathu (body) + Krungthep (bold/heading)."""
    global THAI_FONT_AVAILABLE, FONT_THAI, FONT_THAI_BOLD

    # macOS Sathu + Krungthep — best Thai rendering in ReportLab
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
    noto_paths = [
        os.path.expanduser("~/.claude/skills/geo/fonts/NotoSansThai-Regular.ttf"),
        os.path.expanduser("~/.claude/skills/market/fonts/NotoSansThai-Regular.ttf"),
        "/Library/Fonts/NotoSansThai-Regular.ttf",
    ]
    for p in noto_paths:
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
# COLOR PALETTE
# ============================================================
NAVY = HexColor("#0D1B2A")
DARK_BLUE = HexColor("#1B2A4A")
BRAND_BLUE = HexColor("#2563EB")
BRAND_BLUE_PALE = HexColor("#DBEAFE")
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
BORDER = HexColor("#CBD5E1")

TEXT_DARK = HexColor("#0F172A")
TEXT_PRIMARY = HexColor("#1E293B")
TEXT_SECONDARY = HexColor("#64748B")
TEXT_MUTED = HexColor("#94A3B8")

PAGE = A4
PAGE_W, PAGE_H = PAGE


def score_color(score):
    if score >= 80: return SUCCESS
    elif score >= 60: return BRAND_BLUE
    elif score >= 40: return WARNING
    else: return DANGER


def score_label(score, lang="en"):
    labels = {
        "en": {85: "Excellent", 70: "Good", 55: "Moderate", 40: "Below Average", 0: "Needs Attention"},
        "th": {85: "ยอดเยี่ยม", 70: "ดี", 55: "ปานกลาง", 40: "ต่ำกว่าเกณฑ์", 0: "ต้องปรับปรุง"},
    }
    for threshold in sorted(labels.get(lang, labels["en"]).keys(), reverse=True):
        if score >= threshold:
            return labels.get(lang, labels["en"])[threshold]
    return "N/A"


def grade(score):
    if score >= 90: return "A+"
    elif score >= 80: return "A"
    elif score >= 70: return "B"
    elif score >= 60: return "C"
    elif score >= 50: return "D"
    else: return "F"


# ============================================================
# BILINGUAL TEXT
# ============================================================
MKT_TEXTS = {
    "report_title": {"en": "Marketing Audit Report", "th": "รายงานการตรวจสอบการตลาด"},
    "subtitle": {"en": "Comprehensive Marketing Analysis", "th": "การวิเคราะห์การตลาดอย่างครอบคลุม"},
    "overall_score": {"en": "Overall Marketing Score", "th": "คะแนนการตลาดโดยรวม"},
    "score_breakdown": {"en": "Score Breakdown", "th": "รายละเอียดคะแนน"},
    "key_findings": {"en": "Key Findings", "th": "ผลการค้นพบที่สำคัญ"},
    "action_plan": {"en": "Prioritized Action Plan", "th": "แผนปฏิบัติการตามลำดับความสำคัญ"},
    "quick_wins": {"en": "Quick Wins (This Week)", "th": "ผลลัพธ์เร็ว (สัปดาห์นี้)"},
    "medium_term": {"en": "Medium-Term (1-3 Months)", "th": "ระยะกลาง (1-3 เดือน)"},
    "strategic": {"en": "Strategic (3-6 Months)", "th": "กลยุทธ์ (3-6 เดือน)"},
    "competitors": {"en": "Competitive Landscape", "th": "ภูมิทัศน์การแข่งขัน"},
    "methodology": {"en": "Methodology", "th": "วิธีการวิเคราะห์"},
    "category": {"en": "Category", "th": "หมวดหมู่"},
    "score": {"en": "Score", "th": "คะแนน"},
    "weight": {"en": "Weight", "th": "น้ำหนัก"},
    "status": {"en": "Status", "th": "สถานะ"},
    "severity": {"en": "Severity", "th": "ระดับความรุนแรง"},
    "finding": {"en": "Finding", "th": "ผลการค้นพบ"},
    "executive_summary": {"en": "Executive Summary", "th": "สรุปผลการวิเคราะห์"},
    "confidential": {"en": "Confidential", "th": "เอกสารลับ"},
    "generated": {"en": "Generated", "th": "สร้างเมื่อ"},
    "page": {"en": "Page", "th": "หน้า"},
    "what_we_measure": {"en": "What We Measure", "th": "สิ่งที่เราวัด"},
}


def t(key, lang="en"):
    entry = MKT_TEXTS.get(key, {})
    return entry.get(lang, entry.get("en", key))


def bilingual(key):
    entry = MKT_TEXTS.get(key, {})
    return entry.get("en", key), entry.get("th", "")


# ============================================================
# DONUT GAUGE
# ============================================================
def create_donut_gauge(score, size=160, label=""):
    d = Drawing(size, size + 20)
    cx, cy = size / 2, size / 2 + 10
    outer_r = size / 2 - 10
    inner_r = outer_r - 16

    # Background track
    for deg in range(0, 360, 2):
        rad = math.radians(deg)
        x1 = cx + (inner_r + 1) * math.cos(rad)
        y1 = cy + (inner_r + 1) * math.sin(rad)
        x2 = cx + (outer_r - 1) * math.cos(rad)
        y2 = cy + (outer_r - 1) * math.sin(rad)
        d.add(Line(x1, y1, x2, y2, strokeColor=BG_MEDIUM, strokeWidth=1))

    color = score_color(score)
    arc_degrees = (score / 100) * 360

    if arc_degrees > 0:
        d.add(Wedge(cx, cy, outer_r, 90, 90 - arc_degrees,
                     fillColor=color, strokeColor=None))
        d.add(Circle(cx, cy, inner_r, fillColor=BG_WHITE, strokeColor=None))

    d.add(Circle(cx, cy, inner_r - 2, fillColor=BG_WHITE, strokeColor=None))
    d.add(String(cx, cy + 8, str(int(score)),
                 fontSize=32, fontName=FONT_BOLD,
                 fillColor=TEXT_DARK, textAnchor='middle'))
    d.add(String(cx, cy - 10, "/100",
                 fontSize=11, fontName=FONT_BODY,
                 fillColor=TEXT_SECONDARY, textAnchor='middle'))

    if label:
        d.add(String(cx, 3, label, fontSize=9, fontName=FONT_BODY,
                     fillColor=TEXT_SECONDARY, textAnchor='middle'))
    return d


# ============================================================
# HORIZONTAL BAR CHART
# ============================================================
def create_bar_chart(categories, scores, width=460, bar_height=24):
    items = list(zip(categories, scores))
    gap = 10
    total_height = len(items) * (bar_height + gap) + 20
    d = Drawing(width, total_height)

    bar_max_width = 250
    label_x = 5
    bar_x = 170
    start_y = total_height - 30

    for i, (name, s) in enumerate(items):
        y = start_y - (i * (bar_height + gap))
        is_thai = any(ord(c) > 3584 for c in name)
        font = FONT_THAI if THAI_FONT_AVAILABLE and is_thai else FONT_BODY
        fsize = 12 if is_thai else 9
        d.add(String(label_x, y + 7, name[:24], fontSize=fsize, fontName=font,
                     fillColor=TEXT_PRIMARY, textAnchor='start'))
        d.add(Rect(bar_x, y, bar_max_width, bar_height,
                    fillColor=BG_LIGHT, strokeColor=None, rx=4, ry=4))
        bar_width = max((s / 100) * bar_max_width, 3)
        color = score_color(s)
        d.add(Rect(bar_x, y, bar_width, bar_height,
                    fillColor=color, strokeColor=None, rx=4, ry=4))
        d.add(String(bar_x + bar_max_width + 12, y + 7, f"{int(s)}/100",
                     fontSize=10, fontName=FONT_BOLD,
                     fillColor=TEXT_DARK, textAnchor='start'))
    return d


# ============================================================
# STYLES
# ============================================================
def build_styles(lang="en"):
    styles = getSampleStyleSheet()
    thai_body = FONT_THAI if lang in ("th", "both") and THAI_FONT_AVAILABLE else FONT_BODY
    thai_bold = FONT_THAI_BOLD if lang in ("th", "both") and THAI_FONT_AVAILABLE else FONT_BOLD

    for name, font, size, color, space_b, space_a, align, leading in [
        ('CoverTitle', FONT_BOLD, 30, NAVY, 0, 4, TA_LEFT, 36),
        ('CoverTitleTH', thai_bold, 26, DARK_BLUE, 0, 12, TA_LEFT, 34),
        ('CoverSub', FONT_BODY, 13, TEXT_SECONDARY, 0, 20, TA_LEFT, 16),
        ('CoverSubTH', thai_body, 16, TEXT_SECONDARY, 0, 14, TA_LEFT, 22),
        ('SectionH', FONT_BOLD, 18, NAVY, 16, 8, TA_LEFT, 22),
        ('SectionHTH', thai_bold, 18, DARK_BLUE, 2, 10, TA_LEFT, 24),
        ('SubH', FONT_BOLD, 13, BRAND_BLUE, 14, 6, TA_LEFT, 16),
        ('SubHTH', thai_bold, 15, BRAND_BLUE, 4, 6, TA_LEFT, 21),
        ('Body', FONT_BODY, 10, TEXT_PRIMARY, 3, 3, TA_JUSTIFY, 15),
        ('BodyTH', thai_body, 13, TEXT_PRIMARY, 2, 4, TA_JUSTIFY, 20),
        ('Small', FONT_BODY, 8, TEXT_MUTED, 2, 2, TA_LEFT, 10),
        ('SmallTH', thai_body, 11, TEXT_MUTED, 2, 2, TA_LEFT, 16),
        ('Rec', FONT_BODY, 10, TEXT_PRIMARY, 3, 3, TA_LEFT, 15),
    ]:
        styles.add(ParagraphStyle(
            name=name, fontName=font, fontSize=size, textColor=color,
            spaceBefore=space_b, spaceAfter=space_a, alignment=align, leading=leading,
            leftIndent=15 if name == 'Rec' else 0,
        ))
    return styles


# ============================================================
# TABLE STYLE
# ============================================================
def pro_table_style(header_color=NAVY):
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
# HEADER/FOOTER
# ============================================================
class _Meta:
    brand_name = ""
    lang = "en"
    agency_name = ""

_meta = _Meta()


def header_footer(canvas, doc):
    canvas.saveState()
    w, h = PAGE

    canvas.setStrokeColor(BRAND_BLUE)
    canvas.setLineWidth(2.5)
    canvas.line(40, h - 35, w - 40, h - 35)

    canvas.setFont(FONT_BODY, 7)
    canvas.setFillColor(TEXT_MUTED)
    txt = t("report_title", _meta.lang)
    if _meta.brand_name:
        txt += f" — {_meta.brand_name}"
    canvas.drawString(42, h - 30, txt)
    if _meta.agency_name:
        canvas.drawRightString(w - 42, h - 30, _meta.agency_name)

    canvas.setStrokeColor(BORDER)
    canvas.setLineWidth(0.5)
    canvas.line(40, 35, w - 40, 35)

    canvas.setFont(FONT_BODY, 7)
    canvas.setFillColor(TEXT_MUTED)
    canvas.drawString(42, 23, f"{t('generated', _meta.lang)} {datetime.now().strftime('%B %d, %Y')}")
    canvas.drawCentredString(w / 2, 23, t("confidential", _meta.lang))
    canvas.drawRightString(w - 42, 23, f"{t('page', _meta.lang)} {doc.page}")

    canvas.restoreState()


# ============================================================
# SECTION HELPERS
# ============================================================
def section_heading(elements, styles, key, lang="en"):
    en_text, th_text = bilingual(key)
    elements.append(Paragraph(en_text, styles['SectionH']))
    if lang in ("th", "both") and th_text and THAI_FONT_AVAILABLE:
        elements.append(Paragraph(th_text, styles['SectionHTH']))
    elements.append(HRFlowable(width="100%", thickness=2, color=BRAND_BLUE, spaceAfter=12))


def sub_heading(elements, styles, key, lang="en"):
    en_text, th_text = bilingual(key)
    elements.append(Paragraph(en_text, styles['SubH']))
    if lang in ("th", "both") and th_text and THAI_FONT_AVAILABLE:
        elements.append(Paragraph(th_text, styles['SubHTH']))


# ============================================================
# MAIN GENERATOR
# ============================================================
def generate_report(data, output_path="MARKETING-REPORT.pdf", lang="en"):
    _meta.brand_name = data.get("brand_name", "")
    _meta.lang = lang
    _meta.agency_name = data.get("agency_name", "")

    doc = SimpleDocTemplate(
        output_path, pagesize=PAGE,
        topMargin=50, bottomMargin=50, leftMargin=42, rightMargin=42,
    )

    styles = build_styles(lang)
    elements = []

    url = data.get("url", "example.com")
    date_str = data.get("date", datetime.now().strftime("%B %d, %Y"))
    overall_score = data.get("overall_score", 0)
    brand_name = data.get("brand_name", url)
    agency_name = data.get("agency_name", "")
    exec_summary = data.get("executive_summary", "")

    categories = data.get("categories", {})
    cat_names = list(categories.keys()) if categories else [
        "Content & Messaging", "Conversion Optimization", "SEO & Discoverability",
        "Competitive Positioning", "Brand & Trust", "Growth & Strategy"
    ]
    cat_scores = [categories.get(c, {}).get("score", 50) for c in cat_names] if categories else [65, 58, 72, 55, 68, 60]

    # ============================================================
    # COVER PAGE
    # ============================================================
    elements.append(Spacer(1, 40))

    # Accent bar
    bar_d = Drawing(PAGE_W - 84, 6)
    bar_d.add(Rect(0, 0, PAGE_W - 84, 6, fillColor=BRAND_BLUE, strokeColor=None, rx=3, ry=3))
    elements.append(bar_d)
    elements.append(Spacer(1, 30))

    elements.append(Paragraph("Marketing Audit Report", styles['CoverTitle']))
    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        elements.append(Paragraph("รายงานการตรวจสอบการตลาด", styles['CoverTitleTH']))

    elements.append(Paragraph(
        f"Comprehensive Marketing Analysis for <b>{brand_name}</b>",
        styles['CoverSub']
    ))
    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        elements.append(Paragraph(
            f"การวิเคราะห์การตลาดอย่างครอบคลุมสำหรับ <b>{brand_name}</b>",
            styles['CoverSubTH']
        ))

    elements.append(HRFlowable(width="100%", thickness=1, color=BORDER, spaceAfter=16))

    # Details card
    detail_rows = [
        ("Website", url),
        ("Date", date_str),
        ("Score", f"{int(overall_score)}/100 — Grade {grade(overall_score)}"),
    ]
    if agency_name:
        detail_rows.append(("Agency", agency_name))

    details_table = Table(detail_rows, colWidths=[100, 380])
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
    elements.append(Spacer(1, 30))

    # Score gauge
    gauge = create_donut_gauge(overall_score, 200, f"Grade: {grade(overall_score)}")
    gauge_table = Table([[gauge]], colWidths=[PAGE_W - 84])
    gauge_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    elements.append(gauge_table)
    elements.append(Spacer(1, 16))

    color = score_color(overall_score)
    en_label = score_label(overall_score, "en")
    elements.append(Paragraph(
        f'<font color="{color.hexval()}" size="18"><b>{en_label}</b></font>',
        ParagraphStyle('V', parent=styles['Body'], alignment=TA_CENTER, fontSize=18)
    ))
    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        th_label = score_label(overall_score, "th")
        elements.append(Paragraph(
            f'<font color="{color.hexval()}" size="14">{th_label}</font>',
            ParagraphStyle('VTH', parent=styles['BodyTH'], alignment=TA_CENTER, fontSize=14)
        ))

    elements.append(PageBreak())

    # ============================================================
    # EXECUTIVE SUMMARY
    # ============================================================
    section_heading(elements, styles, "executive_summary", lang)

    if exec_summary:
        elements.append(Paragraph(exec_summary, styles['Body']))
    else:
        elements.append(Paragraph(
            f"This marketing audit evaluates <b>{brand_name}</b> ({url}) across six key dimensions "
            f"of marketing effectiveness. The overall score is <b>{int(overall_score)}/100</b> "
            f"(Grade: {grade(overall_score)}), placing it in the <b>{score_label(overall_score)}</b> tier.",
            styles['Body']
        ))

    exec_summary_th = data.get("executive_summary_th", "")
    if exec_summary_th and lang in ("th", "both") and THAI_FONT_AVAILABLE:
        elements.append(Spacer(1, 8))
        elements.append(Paragraph(exec_summary_th, styles['BodyTH']))

    elements.append(Spacer(1, 16))

    # ============================================================
    # SCORE BREAKDOWN
    # ============================================================
    section_heading(elements, styles, "score_breakdown", lang)

    # Bar chart
    chart = create_bar_chart(cat_names, cat_scores)
    elements.append(chart)
    elements.append(Spacer(1, 14))

    # Score table
    weights = ["25%", "20%", "20%", "15%", "10%", "10%"]
    score_data = [[t("category", lang), t("score", lang), t("weight", lang), t("status", lang)]]
    for i, (name, s) in enumerate(zip(cat_names, cat_scores)):
        status = "Strong" if s >= 75 else "Needs Work" if s >= 50 else "Critical"
        if lang == "th" and THAI_FONT_AVAILABLE:
            status = "แข็งแกร่ง" if s >= 75 else "ต้องปรับปรุง" if s >= 50 else "วิกฤต"
        w = weights[i] if i < len(weights) else "—"
        score_data.append([name, f"{int(s)}/100", w, status])

    st = Table(score_data, colWidths=[180, 70, 60, 100])
    st_style = pro_table_style()
    for i in range(1, len(score_data)):
        val = int(score_data[i][1].split("/")[0])
        c = score_color(val)
        st_style.add('TEXTCOLOR', (1, i), (1, i), c)
        st_style.add('FONTNAME', (1, i), (1, i), FONT_BOLD)
    st.setStyle(st_style)
    elements.append(st)

    elements.append(PageBreak())

    # ============================================================
    # KEY FINDINGS
    # ============================================================
    section_heading(elements, styles, "key_findings", lang)

    findings = data.get("findings", [])
    if not findings:
        findings = [
            {"severity": "Critical", "finding": "Homepage headline lacks clarity"},
            {"severity": "High", "finding": "No social proof on homepage"},
            {"severity": "High", "finding": "Primary CTA uses generic text"},
            {"severity": "Medium", "finding": "Missing meta descriptions on key landing pages"},
            {"severity": "Medium", "finding": "No email capture mechanism"},
            {"severity": "Low", "finding": "Blog content lacks internal linking to product pages"},
        ]

    severity_colors = {
        "Critical": DANGER, "High": CORAL, "Medium": WARNING, "Low": BRAND_BLUE,
    }
    severity_icons = {
        "Critical": "●", "High": "▲", "Medium": "■", "Low": "◆",
    }

    sev_h = t("severity", lang)
    find_h = t("finding", lang)
    findings_data = [[sev_h, find_h]]
    for f in findings:
        sev = f.get("severity", "Medium")
        finding_text = f.get("finding", "")
        findings_data.append([sev, Paragraph(finding_text, styles['Body'])])

    ft = Table(findings_data, colWidths=[70, 410])
    ft_style = pro_table_style()
    for i, f in enumerate(findings, 1):
        c = severity_colors.get(f.get("severity", "Medium"), WARNING)
        ft_style.add('TEXTCOLOR', (0, i), (0, i), c)
        ft_style.add('FONTNAME', (0, i), (0, i), FONT_BOLD)
        ft_style.add('ALIGN', (0, i), (0, i), 'CENTER')
    ft.setStyle(ft_style)
    elements.append(ft)

    elements.append(PageBreak())

    # ============================================================
    # ACTION PLAN
    # ============================================================
    section_heading(elements, styles, "action_plan", lang)

    def render_actions(items, defaults):
        items_to_use = items or defaults
        for i, action in enumerate(items_to_use, 1):
            elements.append(Paragraph(f"<b>{i}.</b> {action}", styles['Rec']))

    # Quick Wins
    sub_heading(elements, styles, "quick_wins", lang)
    qw = data.get("quick_wins", [
        "Rewrite homepage headline to be specific and benefit-driven",
        "Add 3-5 client logos or trust badges above the fold",
        "Change primary CTA to value-driven text",
        "Add meta descriptions to top 5 landing pages",
    ])
    render_actions(qw, qw)
    elements.append(Spacer(1, 12))

    # Medium-Term
    sub_heading(elements, styles, "medium_term", lang)
    mt = data.get("medium_term", [
        "Build email capture funnel with lead magnet",
        "Create comparison pages for top 3 competitors",
        "Develop 3 case studies with measurable results",
        "Implement blog content strategy targeting high-intent keywords",
    ])
    render_actions(mt, mt)
    elements.append(Spacer(1, 12))

    # Strategic
    sub_heading(elements, styles, "strategic", lang)
    strat = data.get("strategic", [
        "Launch referral program with incentive structure",
        "Build content authority hub with pillar content",
        "Implement full-funnel retargeting campaign",
        "Develop pricing optimization based on value metrics",
    ])
    render_actions(strat, strat)

    elements.append(PageBreak())

    # ============================================================
    # COMPETITOR SNAPSHOT
    # ============================================================
    if data.get("competitors"):
        section_heading(elements, styles, "competitors", lang)

        comp_data = [["", data.get("brand_name", "Target")] +
                     [c.get("name", f"Comp {i+1}") for i, c in enumerate(data["competitors"][:3])]]
        for row_name in ["Positioning", "Pricing", "Social Proof", "Content"]:
            row = [row_name, "—"]
            for comp in data["competitors"][:3]:
                row.append(comp.get(row_name.lower().replace(" ", "_"), "—"))
            while len(row) < len(comp_data[0]):
                row.append("—")
            comp_data.append(row)

        col_count = len(comp_data[0])
        col_w = (PAGE_W - 84) / col_count
        ct = Table(comp_data, colWidths=[col_w] * col_count)
        ct.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("TEXTCOLOR", (0, 0), (-1, 0), white),
            ("FONTNAME", (0, 0), (-1, 0), FONT_BOLD),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, BG_LIGHT]),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("FONTNAME", (0, 1), (0, -1), FONT_BOLD),
        ]))
        elements.append(ct)
        elements.append(PageBreak())

    # ============================================================
    # METHODOLOGY
    # ============================================================
    section_heading(elements, styles, "methodology", lang)

    elements.append(Paragraph(
        "This audit evaluates six key dimensions of marketing effectiveness. "
        "Each category is scored 0-100 based on industry best practices and competitive benchmarks.",
        styles['Body']
    ))
    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        elements.append(Paragraph(
            "การตรวจสอบนี้ประเมิน 6 มิติหลักของประสิทธิภาพการตลาด "
            "แต่ละหมวดหมู่ให้คะแนน 0-100 ตามแนวปฏิบัติที่ดีของอุตสาหกรรมและมาตรฐานการแข่งขัน",
            styles['BodyTH']
        ))
    elements.append(Spacer(1, 10))

    method_data = [
        [t("category", lang), t("weight", lang), t("what_we_measure", lang)],
        ["Content & Messaging", "25%", "Copy quality, value proposition clarity, CTA effectiveness"],
        ["Conversion Optimization", "20%", "Funnel design, forms, social proof, friction reduction"],
        ["SEO & Discoverability", "20%", "On-page SEO, technical SEO, content structure"],
        ["Competitive Positioning", "15%", "Market differentiation, pricing, alternatives strategy"],
        ["Brand & Trust", "10%", "Design quality, trust signals, authority indicators"],
        ["Growth & Strategy", "10%", "Pricing strategy, acquisition channels, retention"],
    ]

    mt_table = Table(method_data, colWidths=[150, 50, 280])
    mt_table.setStyle(pro_table_style())
    elements.append(mt_table)

    elements.append(Spacer(1, 30))
    elements.append(HRFlowable(width="100%", thickness=0.5, color=BORDER, spaceAfter=8))

    disclaimer = "Generated by AI Marketing Suite — Scores based on automated analysis and industry benchmarks."
    elements.append(Paragraph(disclaimer, styles['Small']))
    if lang in ("th", "both") and THAI_FONT_AVAILABLE:
        elements.append(Paragraph(
            "สร้างโดย AI Marketing Suite — คะแนนอิงตามการวิเคราะห์อัตโนมัติและมาตรฐานอุตสาหกรรม",
            styles['SmallTH']
        ))

    # BUILD
    doc.build(elements, onFirstPage=header_footer, onLaterPages=header_footer)
    return output_path


# ============================================================
# CLI
# ============================================================
def main():
    lang = "en"
    args = sys.argv[1:]
    if "--lang" in args:
        idx = args.index("--lang")
        if idx + 1 < len(args):
            lang = args[idx + 1]
            args = args[:idx] + args[idx+2:]

    if not args:
        sample_data = {
            "url": "https://example.com",
            "date": datetime.now().strftime("%B %d, %Y"),
            "overall_score": 62,
            "brand_name": "Example Co",
            "agency_name": "Marketing Agency",
            "executive_summary": (
                "This marketing audit reveals several high-impact opportunities to improve "
                "conversion rates and strengthen competitive positioning. The website has solid "
                "content foundations but is underperforming in conversion optimization."
            ),
            "executive_summary_th": (
                "การตรวจสอบการตลาดนี้เผยให้เห็นโอกาสที่มีผลกระทบสูงหลายประการในการปรับปรุง"
                "อัตราการแปลงและเสริมความแข็งแกร่งในการแข่งขัน เว็บไซต์มีพื้นฐานเนื้อหาที่ดี"
                "แต่ยังมีประสิทธิภาพต่ำในด้านการเพิ่มประสิทธิภาพการแปลง"
            ),
            "categories": {
                "Content & Messaging": {"score": 68, "weight": "25%"},
                "Conversion Optimization": {"score": 52, "weight": "20%"},
                "SEO & Discoverability": {"score": 74, "weight": "20%"},
                "Competitive Positioning": {"score": 48, "weight": "15%"},
                "Brand & Trust": {"score": 70, "weight": "10%"},
                "Growth & Strategy": {"score": 55, "weight": "10%"},
            },
            "findings": [
                {"severity": "Critical", "finding": "Homepage headline is generic — doesn't communicate specific value"},
                {"severity": "Critical", "finding": "No social proof visible above the fold"},
                {"severity": "High", "finding": "Primary CTA button says 'Submit' — should use value-driven text"},
                {"severity": "High", "finding": "Pricing page lacks comparison features"},
                {"severity": "Medium", "finding": "Missing competitor comparison pages"},
                {"severity": "Low", "finding": "Social media links in footer but no social proof integration"},
            ],
            "competitors": [
                {"name": "Comp A", "positioning": "All-in-one platform", "pricing": "$49-199/mo", "social_proof": "10K+ users", "content": "Active blog"},
                {"name": "Comp B", "positioning": "Enterprise focus", "pricing": "Custom", "social_proof": "Fortune 500 logos", "content": "Whitepapers"},
                {"name": "Comp C", "positioning": "Budget-friendly", "pricing": "Free-$29/mo", "social_proof": "4.8★ G2", "content": "YouTube"},
            ],
        }

        output = "MARKETING-REPORT-sample.pdf"
        generate_report(sample_data, output, lang=lang)
        print(f"✓ Sample report generated: {output} (lang={lang})")
        return

    input_file = args[0]
    output_file = args[1] if len(args) > 1 else "MARKETING-REPORT.pdf"

    with open(input_file, "r") as f:
        data = json.load(f)

    generate_report(data, output_file, lang=lang)
    print(f"✓ Report generated: {output_file} (lang={lang})")


if __name__ == "__main__":
    main()
