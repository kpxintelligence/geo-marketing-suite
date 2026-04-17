#!/usr/bin/env python3
"""
SKILLS_GUIDE PDF Generator
Converts SKILLS_GUIDE.md to a beautiful PDF with Thai font support
"""

import sys
import re
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm, cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ── Font Registration ──────────────────────────────────────────────────────────
FONT_PATH = "/Library/Fonts/Arial Unicode.ttf"
pdfmetrics.registerFont(TTFont("ArialUnicode", FONT_PATH))
pdfmetrics.registerFont(TTFont("ArialUnicodeBd", FONT_PATH))  # Use same for bold

# ── Color Palette ──────────────────────────────────────────────────────────────
C_DARK      = colors.HexColor("#1a1a2e")   # Dark navy
C_PRIMARY   = colors.HexColor("#0f3460")   # Deep blue
C_ACCENT    = colors.HexColor("#e94560")   # Red accent
C_TEAL      = colors.HexColor("#16213e")   # Teal dark
C_LIGHT     = colors.HexColor("#f5f5f5")   # Light gray
C_WHITE     = colors.white
C_GOLD      = colors.HexColor("#f5a623")   # Gold
C_GREEN     = colors.HexColor("#27ae60")   # Green
C_BLUE_LIGHT = colors.HexColor("#3498db")  # Light blue
C_PURPLE    = colors.HexColor("#8e44ad")   # Purple
C_ORANGE    = colors.HexColor("#e67e22")   # Orange

# Category colors
CAT_COLORS = {
    "Core":        colors.HexColor("#e94560"),
    "Audit":       colors.HexColor("#3498db"),
    "Content":     colors.HexColor("#27ae60"),
    "Intelligence": colors.HexColor("#8e44ad"),
    "Workflow":    colors.HexColor("#e67e22"),
}

# ── Styles ─────────────────────────────────────────────────────────────────────
def make_styles():
    styles = getSampleStyleSheet()
    base = dict(fontName="ArialUnicode", leading=16)

    return {
        "cover_title": ParagraphStyle("CoverTitle",
            fontName="ArialUnicode", fontSize=32, leading=40,
            textColor=C_WHITE, alignment=1, spaceAfter=10),

        "cover_sub": ParagraphStyle("CoverSub",
            fontName="ArialUnicode", fontSize=16, leading=22,
            textColor=colors.HexColor("#aaaacc"), alignment=1, spaceAfter=6),

        "cover_date": ParagraphStyle("CoverDate",
            fontName="ArialUnicode", fontSize=11, leading=16,
            textColor=C_GOLD, alignment=1),

        "h1": ParagraphStyle("H1",
            fontName="ArialUnicode", fontSize=22, leading=28,
            textColor=C_PRIMARY, spaceBefore=20, spaceAfter=10,
            borderPad=6),

        "h2": ParagraphStyle("H2",
            fontName="ArialUnicode", fontSize=16, leading=22,
            textColor=C_WHITE, spaceBefore=16, spaceAfter=8),

        "h3": ParagraphStyle("H3",
            fontName="ArialUnicode", fontSize=13, leading=18,
            textColor=C_DARK, spaceBefore=12, spaceAfter=6),

        "body": ParagraphStyle("Body",
            fontName="ArialUnicode", fontSize=10, leading=16,
            textColor=colors.HexColor("#333333"), spaceAfter=4),

        "bullet": ParagraphStyle("Bullet",
            fontName="ArialUnicode", fontSize=10, leading=15,
            textColor=colors.HexColor("#333333"), spaceAfter=3,
            leftIndent=15, bulletIndent=0),

        "table_header": ParagraphStyle("TH",
            fontName="ArialUnicode", fontSize=9, leading=13,
            textColor=C_WHITE, alignment=1),

        "table_cell": ParagraphStyle("TC",
            fontName="ArialUnicode", fontSize=9, leading=13,
            textColor=C_DARK),

        "skill_num": ParagraphStyle("SkillNum",
            fontName="ArialUnicode", fontSize=28, leading=32,
            textColor=C_WHITE, alignment=1),

        "skill_name": ParagraphStyle("SkillName",
            fontName="ArialUnicode", fontSize=14, leading=18,
            textColor=C_WHITE, alignment=1, spaceAfter=4),

        "label": ParagraphStyle("Label",
            fontName="ArialUnicode", fontSize=9, leading=13,
            textColor=colors.HexColor("#666666"), spaceBefore=6),

        "value": ParagraphStyle("Value",
            fontName="ArialUnicode", fontSize=10, leading=15,
            textColor=C_DARK, spaceAfter=4),

        "stat_box": ParagraphStyle("StatBox",
            fontName="ArialUnicode", fontSize=20, leading=24,
            textColor=C_ACCENT, alignment=1),

        "stat_label": ParagraphStyle("StatLabel",
            fontName="ArialUnicode", fontSize=9, leading=13,
            textColor=colors.HexColor("#666666"), alignment=1),

        "toc": ParagraphStyle("TOC",
            fontName="ArialUnicode", fontSize=11, leading=18,
            textColor=C_DARK),

        "toc_cat": ParagraphStyle("TOCCat",
            fontName="ArialUnicode", fontSize=10, leading=16,
            textColor=colors.HexColor("#555555"), leftIndent=20),

        "code": ParagraphStyle("Code",
            fontName="ArialUnicode", fontSize=9, leading=14,
            textColor=colors.HexColor("#d63031"),
            backColor=colors.HexColor("#ffeaa7"),
            borderPad=4, leftIndent=10),
    }

# ── Page Template ──────────────────────────────────────────────────────────────
PAGE_W, PAGE_H = A4

def on_page(canvas, doc):
    """Header & footer on every page except cover"""
    if doc.page <= 1:
        return
    canvas.saveState()
    # Header bar
    canvas.setFillColor(C_PRIMARY)
    canvas.rect(0, PAGE_H - 30*mm, PAGE_W, 30*mm, fill=1, stroke=0)
    canvas.setFont("ArialUnicode", 9)
    canvas.setFillColor(C_WHITE)
    canvas.drawString(20*mm, PAGE_H - 17*mm, "GEO Skills Guide — คู่มือ 18 Skills")
    canvas.drawRightString(PAGE_W - 20*mm, PAGE_H - 17*mm, "AI Visibility Optimization")
    # Footer
    canvas.setFillColor(C_LIGHT)
    canvas.rect(0, 0, PAGE_W, 18*mm, fill=1, stroke=0)
    canvas.setFillColor(colors.HexColor("#888888"))
    canvas.setFont("ArialUnicode", 8)
    canvas.drawString(20*mm, 8*mm, "© 2026 GEO Framework — Generative Engine Optimization")
    canvas.drawRightString(PAGE_W - 20*mm, 8*mm, f"Page {doc.page}")
    canvas.restoreState()

# ── Cover Page ─────────────────────────────────────────────────────────────────
def build_cover(styles):
    story = []
    # Dark background cover table
    cover_data = [[
        Paragraph("🤖", ParagraphStyle("Emoji",
            fontName="ArialUnicode", fontSize=48, leading=58, alignment=1)),
    ]]
    # Background box
    cover_bg = Table([[
        Paragraph("GEO SKILLS GUIDE", styles["cover_title"]),
    ]], colWidths=[160*mm])
    cover_bg.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), C_PRIMARY),
        ("TOPPADDING", (0,0), (-1,-1), 40),
        ("BOTTOMPADDING", (0,0), (-1,-1), 40),
        ("LEFTPADDING", (0,0), (-1,-1), 20),
        ("RIGHTPADDING", (0,0), (-1,-1), 20),
        ("ROUNDEDCORNERS", [8]),
    ]))
    story.append(Spacer(1, 40*mm))
    story.append(cover_bg)
    story.append(Spacer(1, 8*mm))

    sub = Table([[
        Paragraph("คู่มืออธิบาย 18 Skills แบบละเอียด", ParagraphStyle("Sub2",
            fontName="ArialUnicode", fontSize=18, leading=24,
            textColor=C_PRIMARY, alignment=1)),
    ]], colWidths=[160*mm])
    sub.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#f0f4ff")),
        ("TOPPADDING", (0,0), (-1,-1), 12),
        ("BOTTOMPADDING", (0,0), (-1,-1), 12),
        ("ROUNDEDCORNERS", [6]),
    ]))
    story.append(sub)
    story.append(Spacer(1, 10*mm))

    # Stats row
    stats = [
        ("18", "Total Skills"),
        ("5", "Categories"),
        ("593", "Lines of Detail"),
        ("100%", "AI Optimized"),
    ]
    stat_cells = []
    for val, lbl in stats:
        cell = Table([[
            Paragraph(val, ParagraphStyle("SV", fontName="ArialUnicode",
                fontSize=22, leading=26, textColor=C_ACCENT, alignment=1)),
        ],[
            Paragraph(lbl, ParagraphStyle("SL", fontName="ArialUnicode",
                fontSize=8, leading=12, textColor=colors.HexColor("#666666"), alignment=1)),
        ]], colWidths=[35*mm])
        cell.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,-1), C_LIGHT),
            ("TOPPADDING", (0,0), (-1,-1), 10),
            ("BOTTOMPADDING", (0,0), (-1,-1), 10),
            ("ROUNDEDCORNERS", [6]),
        ]))
        stat_cells.append(cell)

    stat_row = Table([stat_cells], colWidths=[40*mm]*4)
    stat_row.setStyle(TableStyle([
        ("LEFTPADDING", (0,0), (-1,-1), 4),
        ("RIGHTPADDING", (0,0), (-1,-1), 4),
    ]))
    story.append(stat_row)
    story.append(Spacer(1, 8*mm))

    # Category badges
    cat_data = []
    for cat, col in CAT_COLORS.items():
        badge = Table([[
            Paragraph(cat, ParagraphStyle("Badge",
                fontName="ArialUnicode", fontSize=10, leading=14,
                textColor=C_WHITE, alignment=1)),
        ]], colWidths=[28*mm])
        badge.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,-1), col),
            ("TOPPADDING", (0,0), (-1,-1), 6),
            ("BOTTOMPADDING", (0,0), (-1,-1), 6),
            ("ROUNDEDCORNERS", [4]),
        ]))
        cat_data.append(badge)

    cat_row = Table([cat_data], colWidths=[32*mm]*5)
    story.append(cat_row)
    story.append(Spacer(1, 10*mm))

    story.append(Paragraph("March 2026", ParagraphStyle("Date",
        fontName="ArialUnicode", fontSize=11, leading=16,
        textColor=colors.HexColor("#888888"), alignment=1)))

    story.append(PageBreak())
    return story

# ── Table of Contents ──────────────────────────────────────────────────────────
def build_toc(styles):
    story = []
    story.append(Paragraph("📋 สารบัญ — Table of Contents", styles["h1"]))
    story.append(HRFlowable(width="100%", thickness=2, color=C_PRIMARY))
    story.append(Spacer(1, 8*mm))

    toc_items = [
        ("1", "ภาพรวม 18 GEO Skills", "Overview"),
        ("2", "หมวด Core — พื้นฐาน", "geo (1 skill)"),
        ("3", "หมวด Audit — ตรวจสอบ", "geo-audit, geo-technical, geo-citability, geo-crawlers (4 skills)"),
        ("4", "หมวด Content — เนื้อหา", "geo-content, geo-schema, geo-multilang, geo-content-writer (4 skills)"),
        ("5", "หมวด Intelligence — วิเคราะห์", "geo-competitor, geo-brand-mentions, geo-monitor, geo-platform-optimizer (4 skills)"),
        ("6", "หมวด Workflow — จัดการ", "geo-onboarding, geo-rag, geo-report, geo-report-pdf, geo-llmstxt (5 skills)"),
        ("7", "ตารางสรุป Skills", "Quick Reference"),
        ("8", "Workflow Order", "ลำดับการใช้งาน"),
    ]

    for num, thai, eng in toc_items:
        row = Table([[
            Paragraph(f"{num}.", ParagraphStyle("TN",
                fontName="ArialUnicode", fontSize=11, leading=16,
                textColor=C_ACCENT)),
            Paragraph(thai, ParagraphStyle("TT",
                fontName="ArialUnicode", fontSize=11, leading=16,
                textColor=C_DARK)),
            Paragraph(f"({eng})", ParagraphStyle("TE",
                fontName="ArialUnicode", fontSize=9, leading=14,
                textColor=colors.HexColor("#888888"))),
        ]], colWidths=[10*mm, 90*mm, 60*mm])
        row.setStyle(TableStyle([
            ("TOPPADDING", (0,0), (-1,-1), 4),
            ("BOTTOMPADDING", (0,0), (-1,-1), 4),
            ("LINEBELOW", (0,0), (-1,-1), 0.5, colors.HexColor("#eeeeee")),
        ]))
        story.append(row)

    story.append(PageBreak())
    return story

# ── Category Header ────────────────────────────────────────────────────────────
def build_cat_header(cat_name, cat_emoji, cat_desc, skill_count, cat_color, styles):
    bg = Table([[
        Paragraph(f"{cat_emoji} หมวด {cat_name}", ParagraphStyle("CatH",
            fontName="ArialUnicode", fontSize=20, leading=26,
            textColor=C_WHITE)),
    ],[
        Paragraph(cat_desc, ParagraphStyle("CatD",
            fontName="ArialUnicode", fontSize=11, leading=16,
            textColor=colors.Color(1,1,1,0.8))),
    ],[
        Paragraph(f"{skill_count} Skills ในหมวดนี้", ParagraphStyle("CatC",
            fontName="ArialUnicode", fontSize=9, leading=14,
            textColor=C_GOLD)),
    ]], colWidths=[160*mm])
    bg.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), cat_color),
        ("TOPPADDING", (0,0), (-1,-1), 14),
        ("BOTTOMPADDING", (0,0), (-1,-1), 14),
        ("LEFTPADDING", (0,0), (-1,-1), 20),
        ("RIGHTPADDING", (0,0), (-1,-1), 20),
        ("ROUNDEDCORNERS", [8]),
    ]))
    return bg

# ── Skill Card ─────────────────────────────────────────────────────────────────
def build_skill_card(num, command, name_th, name_en, cat_color, desc, how_it_works,
                      inputs, outputs, when_to_use, notes, styles):
    items = []

    # Skill header
    header = Table([[
        Table([[
            Paragraph(str(num).zfill(2), ParagraphStyle("SN",
                fontName="ArialUnicode", fontSize=24, leading=28,
                textColor=C_WHITE, alignment=1)),
        ]], colWidths=[18*mm]),
        Table([[
            Paragraph(f"/{command}", ParagraphStyle("CMD",
                fontName="ArialUnicode", fontSize=12, leading=16,
                textColor=C_GOLD)),
            Paragraph(name_th, ParagraphStyle("NTH",
                fontName="ArialUnicode", fontSize=14, leading=18,
                textColor=C_WHITE)),
            Paragraph(name_en, ParagraphStyle("NEN",
                fontName="ArialUnicode", fontSize=9, leading=13,
                textColor=colors.Color(1,1,1,0.7))),
        ]], colWidths=[130*mm]),
    ]], colWidths=[22*mm, 138*mm])
    header.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), cat_color),
        ("TOPPADDING", (0,0), (-1,-1), 12),
        ("BOTTOMPADDING", (0,0), (-1,-1), 12),
        ("LEFTPADDING", (0,0), (-1,-1), 12),
        ("RIGHTPADDING", (0,0), (-1,-1), 12),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("ROUNDEDCORNERS", [6]),
    ]))
    items.append(header)
    items.append(Spacer(1, 3*mm))

    # Description
    items.append(Paragraph("📌 คืออะไร?", ParagraphStyle("SecH",
        fontName="ArialUnicode", fontSize=10, leading=14,
        textColor=cat_color, spaceBefore=4, spaceAfter=3)))
    items.append(Paragraph(desc, styles["body"]))

    # How it works
    if how_it_works:
        items.append(Paragraph("⚙️ วิธีทำงาน", ParagraphStyle("SecH2",
            fontName="ArialUnicode", fontSize=10, leading=14,
            textColor=cat_color, spaceBefore=6, spaceAfter=3)))
        items.append(Paragraph(how_it_works, styles["body"]))

    # Input / Output row
    if inputs or outputs:
        io_data = [[
            Table([[
                Paragraph("📥 Input", ParagraphStyle("IOH",
                    fontName="ArialUnicode", fontSize=9, leading=13,
                    textColor=C_WHITE)),
            ],[
                Paragraph(inputs or "—", ParagraphStyle("IOV",
                    fontName="ArialUnicode", fontSize=9, leading=13,
                    textColor=C_DARK)),
            ]], colWidths=[73*mm]),
            Table([[
                Paragraph("📤 Output", ParagraphStyle("IOH2",
                    fontName="ArialUnicode", fontSize=9, leading=13,
                    textColor=C_WHITE)),
            ],[
                Paragraph(outputs or "—", ParagraphStyle("IOV2",
                    fontName="ArialUnicode", fontSize=9, leading=13,
                    textColor=C_DARK)),
            ]], colWidths=[73*mm]),
        ]]
        io_table = Table(io_data, colWidths=[80*mm, 80*mm])
        io_table.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (0,0), C_PRIMARY),
            ("BACKGROUND", (1,0), (1,0), C_TEAL),
            ("BACKGROUND", (0,1), (0,1), colors.HexColor("#e8f4fd")),
            ("BACKGROUND", (1,1), (1,1), colors.HexColor("#f0f8e8")),
            ("TOPPADDING", (0,0), (-1,-1), 5),
            ("BOTTOMPADDING", (0,0), (-1,-1), 5),
            ("LEFTPADDING", (0,0), (-1,-1), 8),
            ("BOX", (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
            ("INNERGRID", (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
        ]))
        items.append(io_table)
        items.append(Spacer(1, 2*mm))

    # When to use
    if when_to_use:
        items.append(Paragraph("✅ เมื่อไรควรใช้", ParagraphStyle("SecH3",
            fontName="ArialUnicode", fontSize=10, leading=14,
            textColor=cat_color, spaceBefore=6, spaceAfter=3)))
        items.append(Paragraph(when_to_use, styles["body"]))

    # Notes
    if notes:
        note_box = Table([[
            Paragraph(f"💡 {notes}", ParagraphStyle("Note",
                fontName="ArialUnicode", fontSize=9, leading=14,
                textColor=colors.HexColor("#7f6000"))),
        ]], colWidths=[155*mm])
        note_box.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#fff9e6")),
            ("TOPPADDING", (0,0), (-1,-1), 6),
            ("BOTTOMPADDING", (0,0), (-1,-1), 6),
            ("LEFTPADDING", (0,0), (-1,-1), 10),
            ("BOX", (0,0), (-1,-1), 1, C_GOLD),
        ]))
        items.append(note_box)

    items.append(Spacer(1, 5*mm))
    items.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#dddddd")))
    items.append(Spacer(1, 4*mm))

    return items

# ── Summary Table ──────────────────────────────────────────────────────────────
def build_summary_table(styles):
    story = []
    story.append(Paragraph("📊 ตารางสรุป 18 GEO Skills", styles["h1"]))
    story.append(HRFlowable(width="100%", thickness=2, color=C_PRIMARY))
    story.append(Spacer(1, 5*mm))

    headers = ["#", "Command", "ชื่อ (ไทย)", "Category", "หน้าที่หลัก"]
    header_row = [Paragraph(h, styles["table_header"]) for h in headers]

    skills_data = [
        (1, "geo", "GEO Master", "Core", "วิเคราะห์และสั่ง sub-skills"),
        (2, "geo-audit", "Full Audit", "Audit", "ตรวจสอบครบวงจร"),
        (3, "geo-technical", "Technical SEO", "Audit", "Crawlability, Speed, Mobile"),
        (4, "geo-citability", "AI Citability", "Audit", "โอกาสถูกอ้างอิงโดย AI"),
        (5, "geo-crawlers", "AI Crawlers", "Audit", "ตรวจสอบ bot access"),
        (6, "geo-content", "Content Quality", "Content", "E-E-A-T assessment"),
        (7, "geo-schema", "Schema Markup", "Content", "JSON-LD structured data"),
        (8, "geo-multilang", "Multi-language", "Content", "Thai + English localization"),
        (9, "geo-content-writer", "Content Writer", "Content", "เขียนเนื้อหา AI-optimized"),
        (10, "geo-competitor", "Competitor Intel", "Intelligence", "วิเคราะห์คู่แข่ง"),
        (11, "geo-brand-mentions", "Brand Mentions", "Intelligence", "ติดตาม brand citation"),
        (12, "geo-monitor", "GEO Monitor", "Intelligence", "Monitor AI citations"),
        (13, "geo-platform-optimizer", "Platform Optimizer", "Intelligence", "แต่ละ AI platform"),
        (14, "geo-onboarding", "Client Onboarding", "Workflow", "รับข้อมูล client"),
        (15, "geo-rag", "RAG Knowledge", "Workflow", "Knowledge base routing"),
        (16, "geo-report", "GEO Report", "Workflow", "สร้าง client report"),
        (17, "geo-report-pdf", "PDF Report", "Workflow", "Export PDF report"),
        (18, "geo-llmstxt", "LLMs.txt", "Workflow", "สร้าง llms.txt file"),
    ]

    rows = [header_row]
    for num, cmd, name, cat, role in skills_data:
        cat_col = CAT_COLORS.get(cat, C_DARK)
        cat_badge = Table([[
            Paragraph(cat, ParagraphStyle("CB",
                fontName="ArialUnicode", fontSize=7, leading=11,
                textColor=C_WHITE, alignment=1)),
        ]], colWidths=[20*mm])
        cat_badge.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,-1), cat_col),
            ("TOPPADDING", (0,0), (-1,-1), 2),
            ("BOTTOMPADDING", (0,0), (-1,-1), 2),
            ("ROUNDEDCORNERS", [3]),
        ]))
        row = [
            Paragraph(str(num), ParagraphStyle("Num",
                fontName="ArialUnicode", fontSize=9, textColor=C_ACCENT, alignment=1)),
            Paragraph(f"/{cmd}", ParagraphStyle("Cmd",
                fontName="ArialUnicode", fontSize=8, textColor=C_PRIMARY)),
            Paragraph(name, styles["table_cell"]),
            cat_badge,
            Paragraph(role, ParagraphStyle("Role",
                fontName="ArialUnicode", fontSize=8, textColor=colors.HexColor("#555555"))),
        ]
        rows.append(row)

    tbl = Table(rows, colWidths=[8*mm, 32*mm, 38*mm, 25*mm, 57*mm])
    tbl_style = TableStyle([
        ("BACKGROUND", (0,0), (-1,0), C_PRIMARY),
        ("TEXTCOLOR", (0,0), (-1,0), C_WHITE),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 5),
        ("RIGHTPADDING", (0,0), (-1,-1), 5),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [C_WHITE, colors.HexColor("#f5f8ff")]),
        ("BOX", (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
        ("INNERGRID", (0,0), (-1,-1), 0.3, colors.HexColor("#dddddd")),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ])
    tbl.setStyle(tbl_style)
    story.append(tbl)
    story.append(PageBreak())
    return story

# ── Workflow Section ───────────────────────────────────────────────────────────
def build_workflow(styles):
    story = []
    story.append(Paragraph("🔄 Workflow Order — ลำดับการใช้งาน", styles["h1"]))
    story.append(HRFlowable(width="100%", thickness=2, color=C_PRIMARY))
    story.append(Spacer(1, 5*mm))

    phases = [
        ("Phase 1: Onboarding", "📋", C_ORANGE,
         ["/geo-onboarding", "→ รับข้อมูล client, website, business type"],
         "เริ่มต้นทุก engagement ด้วย phase นี้"),

        ("Phase 2: Full Audit", "🔍", colors.HexColor("#3498db"),
         ["/geo-audit (orchestrates):", "  • /geo-technical — ตรวจ technical issues",
          "  • /geo-citability — วิเคราะห์ AI citability score",
          "  • /geo-crawlers — เช็ค AI bot access"],
         "Run ทั้งหมดพร้อมกันผ่าน /geo-audit"),

        ("Phase 3: Content Optimization", "✍️", C_GREEN,
         ["/geo-content — E-E-A-T assessment",
          "/geo-schema — สร้าง/แก้ JSON-LD markup",
          "/geo-multilang — Thai + English localization",
          "/geo-content-writer — เขียนเนื้อหาใหม่"],
         "ทำตาม audit findings"),

        ("Phase 4: Competitive Intelligence", "🎯", C_PURPLE,
         ["/geo-competitor — วิเคราะห์คู่แข่ง",
          "/geo-brand-mentions — เช็ค brand presence",
          "/geo-platform-optimizer — แต่ละ AI platform"],
         "Benchmark against competitors"),

        ("Phase 5: Monitoring", "📊", C_ACCENT,
         ["/geo-monitor — Track AI citations ต่อเนื่อง"],
         "Setup ongoing monitoring"),

        ("Phase 6: Reporting", "📄", C_DARK,
         ["/geo-report — สร้าง comprehensive report",
          "/geo-report-pdf — Export PDF ส่ง client"],
         "Deliver professional report"),

        ("Optional: Infrastructure", "🛠️", C_TEAL,
         ["/geo-rag — Setup knowledge base routing",
          "/geo-llmstxt — สร้าง llms.txt"],
         "Setup ครั้งเดียว ใช้ได้นาน"),
    ]

    for phase_name, emoji, col, steps, tip in phases:
        phase_box = Table([[
            Table([[
                Paragraph(emoji, ParagraphStyle("PE",
                    fontName="ArialUnicode", fontSize=20, leading=24, alignment=1)),
            ]], colWidths=[15*mm]),
            Table([[
                Paragraph(phase_name, ParagraphStyle("PH",
                    fontName="ArialUnicode", fontSize=12, leading=16, textColor=C_WHITE)),
            ]] + [[
                Paragraph(s, ParagraphStyle("PS",
                    fontName="ArialUnicode", fontSize=9, leading=14,
                    textColor=colors.Color(1,1,1,0.9), leftIndent=4)),
            ] for s in steps], colWidths=[130*mm]),
        ]], colWidths=[18*mm, 137*mm])
        phase_box.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,-1), col),
            ("TOPPADDING", (0,0), (-1,-1), 10),
            ("BOTTOMPADDING", (0,0), (-1,-1), 10),
            ("LEFTPADDING", (0,0), (-1,-1), 10),
            ("VALIGN", (0,0), (-1,-1), "TOP"),
            ("ROUNDEDCORNERS", [6]),
        ]))
        story.append(phase_box)

        tip_box = Table([[
            Paragraph(f"💡 Pro tip: {tip}", ParagraphStyle("Tip",
                fontName="ArialUnicode", fontSize=9, leading=13,
                textColor=colors.HexColor("#7f6000"))),
        ]], colWidths=[155*mm])
        tip_box.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#fffde7")),
            ("TOPPADDING", (0,0), (-1,-1), 5),
            ("BOTTOMPADDING", (0,0), (-1,-1), 5),
            ("LEFTPADDING", (0,0), (-1,-1), 12),
            ("LINEABOVE", (0,0), (-1,-1), 0, colors.white),
        ]))
        story.append(tip_box)
        story.append(Spacer(1, 4*mm))

    return story

# ── Main Build ─────────────────────────────────────────────────────────────────
def main():
    output = "/Users/ballbadboy/Downloads/GEO/SKILLS_GUIDE.pdf"
    print(f"Building PDF: {output}")

    doc = SimpleDocTemplate(
        output,
        pagesize=A4,
        leftMargin=20*mm,
        rightMargin=20*mm,
        topMargin=35*mm,
        bottomMargin=22*mm,
    )

    styles = make_styles()
    story = []

    # 1. Cover
    story.extend(build_cover(styles))

    # 2. TOC
    story.extend(build_toc(styles))

    # 3. Overview section
    story.append(Paragraph("1️⃣ ภาพรวม 18 GEO Skills", styles["h1"]))
    story.append(HRFlowable(width="100%", thickness=2, color=C_PRIMARY))
    story.append(Spacer(1, 4*mm))
    overview_text = (
        "GEO Skills คือชุด Skills ที่ถูกออกแบบมาเพื่อ Optimize เว็บไซต์สำหรับ "
        "Generative Engine Optimization (GEO) — การทำให้เว็บไซต์ถูกอ้างอิงโดย "
        "AI ระบบต่างๆ เช่น ChatGPT, Claude, Perplexity, Google AI Overviews "
        "และ Bing Copilot แทนที่จะมุ่งเน้นแค่ Google Search ranking แบบเดิม"
    )
    story.append(Paragraph(overview_text, styles["body"]))
    story.append(Spacer(1, 3*mm))

    # Category overview table
    cat_overview = [
        [Paragraph("Category", styles["table_header"]),
         Paragraph("Skills", styles["table_header"]),
         Paragraph("หน้าที่", styles["table_header"])],
        [Paragraph("🔵 Core", ParagraphStyle("CO", fontName="ArialUnicode", fontSize=10, textColor=C_ACCENT)),
         Paragraph("1 skill", styles["table_cell"]),
         Paragraph("Master orchestrator — รับคำสั่งและกระจายงาน", styles["table_cell"])],
        [Paragraph("🔍 Audit", ParagraphStyle("CA", fontName="ArialUnicode", fontSize=10, textColor=CAT_COLORS["Audit"])),
         Paragraph("4 skills", styles["table_cell"]),
         Paragraph("ตรวจสอบปัญหาและโอกาสทางเทคนิค", styles["table_cell"])],
        [Paragraph("✍️ Content", ParagraphStyle("CC", fontName="ArialUnicode", fontSize=10, textColor=CAT_COLORS["Content"])),
         Paragraph("4 skills", styles["table_cell"]),
         Paragraph("สร้างและ optimize เนื้อหา", styles["table_cell"])],
        [Paragraph("🎯 Intelligence", ParagraphStyle("CI", fontName="ArialUnicode", fontSize=10, textColor=CAT_COLORS["Intelligence"])),
         Paragraph("4 skills", styles["table_cell"]),
         Paragraph("วิเคราะห์และ monitor ข้อมูล", styles["table_cell"])],
        [Paragraph("⚙️ Workflow", ParagraphStyle("CW", fontName="ArialUnicode", fontSize=10, textColor=CAT_COLORS["Workflow"])),
         Paragraph("5 skills", styles["table_cell"]),
         Paragraph("จัดการ process ตั้งแต่ต้นถึงปลาย", styles["table_cell"])],
    ]
    cat_tbl = Table(cat_overview, colWidths=[35*mm, 25*mm, 100*mm])
    cat_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), C_PRIMARY),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [C_WHITE, C_LIGHT]),
        ("TOPPADDING", (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING", (0,0), (-1,-1), 8),
        ("BOX", (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
        ("INNERGRID", (0,0), (-1,-1), 0.3, colors.HexColor("#dddddd")),
    ]))
    story.append(cat_tbl)
    story.append(PageBreak())

    # ── 4. CORE SKILLS ──────────────────────────────────────────────────────────
    story.append(build_cat_header(
        "Core — พื้นฐาน", "🔵",
        "Master orchestrator ที่รับคำสั่งจาก user และกระจายงานไปยัง sub-skills อื่น",
        1, CAT_COLORS["Core"], styles))
    story.append(Spacer(1, 5*mm))

    story.extend(build_skill_card(
        1, "geo", "GEO Master Orchestrator", "Core GEO Analysis Tool",
        CAT_COLORS["Core"],
        desc=(
            "Skill หลักของทั้งระบบ เปรียบเหมือน 'สมอง' ที่รับ URL จาก user "
            "วิเคราะห์ความต้องการ แล้วเรียก sub-skills ที่เหมาะสม "
            "ไม่ได้ทำงานเองทั้งหมด แต่ orchestrate งานทั้งหมดแทน"
        ),
        how_it_works=(
            "รับ URL → ระบุ business type → โหลด domain knowledge ผ่าน geo-rag → "
            "เรียก audit skills → compile ผลลัพธ์ → ส่ง summary กลับ"
        ),
        inputs="URL ของเว็บไซต์, optional: ประเภทธุรกิจ, depth level",
        outputs="GEO score, priority issues list, recommended next steps",
        when_to_use=(
            "ใช้เป็น entry point แรก เมื่อต้องการวิเคราะห์เว็บไซต์ใหม่ "
            "หรือเมื่อไม่แน่ใจว่าควรใช้ skill ไหน"
        ),
        notes="Intelligently routes to specific sub-skills based on what the site needs most",
        styles=styles
    ))
    story.append(PageBreak())

    # ── 5. AUDIT SKILLS ─────────────────────────────────────────────────────────
    story.append(build_cat_header(
        "Audit — ตรวจสอบ", "🔍",
        "Skills สำหรับตรวจสอบ technical issues, AI accessibility, และโอกาสปรับปรุง",
        4, CAT_COLORS["Audit"], styles))
    story.append(Spacer(1, 5*mm))

    audit_skills = [
        (2, "geo-audit", "Full GEO Audit Orchestrator", "Comprehensive Site Audit",
         "Skill สำหรับ run การตรวจสอบครบวงจร โดย spawn sub-agents หลายตัวพร้อมกัน "
         "เพื่อ audit ทุกด้านของเว็บไซต์ในคราวเดียว ประหยัดเวลาและให้ผลครอบคลุม",
         "spawn parallel sub-agents: technical + citability + crawlers → aggregate scores → priority matrix",
         "URL, audit depth (basic/standard/deep)",
         "Overall GEO score (0-100), findings ทุกด้าน, priority action list",
         "ใช้เมื่อ onboard client ใหม่ หรือ quarterly review",
         "Parallel execution ทำให้เร็วกว่า run ทีละ skill 3x"),

        (3, "geo-technical", "Technical SEO + GEO", "Technical Audit Specialist",
         "ตรวจสอบ technical aspects ทั้งหมด: speed, mobile, crawlability, security, "
         "Core Web Vitals, SSR/CSR detection และ JavaScript dependency",
         "fetch page → analyze headers/meta → test mobile → check Core Web Vitals → detect rendering mode",
         "URL",
         "Technical score, specific issues พร้อม fix suggestions, INP/CLS/LCP metrics",
         "เมื่อ site มี technical issues ที่รู้อยู่แล้ว หรือหลัง site redesign",
         "INP (Interaction to Next Paint) แทน FID ใน Core Web Vitals ใหม่"),

        (4, "geo-citability", "AI Citability Score", "Citation Probability Analyzer",
         "วิเคราะห์ว่าเนื้อหาของเว็บไซต์มีโอกาสถูก AI cite มากแค่ไหน "
         "โดยดูจาก content structure, expertise signals, factual density และ authority",
         "analyze content structure → score E-E-A-T signals → check citation patterns → calculate probability",
         "URL หรือ page content",
         "Citability score (0-100), breakdown per factor, specific recommendations",
         "ก่อนเขียน content ใหม่ หรือเพื่อ diagnose ว่าทำไม AI ไม่ cite site",
         "AI models prefer content with clear authorship, dates, statistics, and citations"),

        (5, "geo-crawlers", "AI Crawler Access", "Bot Access Analyzer",
         "ตรวจสอบว่า AI crawlers ต่างๆ (GPTBot, ClaudeBot, PerplexityBot, Googlebot) "
         "สามารถเข้าถึงเว็บไซต์ได้หรือไม่ ผ่าน robots.txt, meta tags, HTTP headers",
         "fetch robots.txt → parse rules → test each bot → check meta robots → analyze headers",
         "URL",
         "Access status per bot, blocked crawlers list, fix recommendations",
         "เมื่อ AI ไม่รู้จัก site เลย หรือ traffic จาก AI referral ต่ำมาก",
         "หลาย site บล็อก GPTBot โดยไม่ตั้งใจ ผ่าน Cloudflare security rules"),
    ]

    for num, cmd, name_th, name_en, desc, how, inp, out, when, note in audit_skills:
        story.extend(build_skill_card(
            num, cmd, name_th, name_en, CAT_COLORS["Audit"],
            desc, how, inp, out, when, note, styles))

    story.append(PageBreak())

    # ── 6. CONTENT SKILLS ───────────────────────────────────────────────────────
    story.append(build_cat_header(
        "Content — เนื้อหา", "✍️",
        "Skills สำหรับสร้าง optimize และ localize เนื้อหาให้เหมาะกับ AI search",
        4, CAT_COLORS["Content"], styles))
    story.append(Spacer(1, 5*mm))

    content_skills = [
        (6, "geo-content", "Content Quality + E-E-A-T", "Content Assessment Specialist",
         "ประเมินคุณภาพเนื้อหาตาม Google E-E-A-T framework (Experience, Expertise, "
         "Authoritativeness, Trustworthiness) และให้ AI citability score พร้อม "
         "ตรวจหา AI-generated content ที่อาจลดความน่าเชื่อถือ",
         "analyze content depth → score E-E-A-T signals → detect AI content → check readability",
         "URL หรือ content text",
         "E-E-A-T score breakdown, specific improvement recommendations",
         "ก่อน publish content ใหม่ หรือ audit existing pages ที่ rank ต่ำ",
         "AI detectors ยังไม่ perfect ใช้เป็น signal เท่านั้น ไม่ใช่ verdict สุดท้าย"),

        (7, "geo-schema", "Schema Markup Generator", "Structured Data Specialist",
         "ตรวจสอบ Schema.org markup ที่มีอยู่ และสร้าง JSON-LD ใหม่ที่ optimize "
         "สำหรับ AI discoverability รวมถึง Organization, Person, Article, "
         "sameAs และ speakable properties",
         "fetch page → detect existing schema → validate → identify gaps → generate optimized JSON-LD",
         "URL",
         "Validated JSON-LD schema ready to implement, validation report",
         "เมื่อ rich snippets ไม่ปรากฏใน Google Search, หรือ Knowledge Panel ไม่มี",
         "speakable property ช่วยให้ Google Assistant อ่านข้อมูล site"),

        (8, "geo-multilang", "Multi-language GEO", "Thai + English Specialist",
         "สร้าง Schema markup และเนื้อหา bilingual สำหรับตลาด Thai + English "
         "รองรับ Thai regulatory terms, business types และ Thai address format "
         "ใน Schema.org",
         "detect language → load Thai domain knowledge → generate bilingual schema → validate Thai-specific fields",
         "URL หรือ business info",
         "Bilingual JSON-LD schema, Thai + English content recommendations",
         "สำหรับธุรกิจไทยที่ต้องการ rank ทั้ง Thai และ English queries",
         "Thai business types เช่น บริษัท จำกัด มี Schema format เฉพาะ"),

        (9, "geo-content-writer", "GEO Content Writer", "AI-Optimized Content Creator",
         "เขียนเนื้อหาใหม่ที่ optimize สำหรับ AI citation โดยใช้ domain knowledge "
         "จาก RAG knowledge base รองรับ FAQ, How-to, Article formats "
         "พร้อม citation hooks และ factual anchors",
         "load domain knowledge → analyze existing content gaps → write with GEO best practices",
         "Topic, business type, content format (FAQ/How-to/Article)",
         "Ready-to-publish content พร้อม metadata, headers, citation-ready facts",
         "เมื่อต้องการสร้าง content ใหม่ หรือ refresh content เก่าที่ไม่ได้ผล",
         "เนื้อหาที่มี statistics, specific claims, และ expert quotes ถูก cite มากกว่า 3x"),
    ]

    for num, cmd, name_th, name_en, desc, how, inp, out, when, note in content_skills:
        story.extend(build_skill_card(
            num, cmd, name_th, name_en, CAT_COLORS["Content"],
            desc, how, inp, out, when, note, styles))

    story.append(PageBreak())

    # ── 7. INTELLIGENCE SKILLS ──────────────────────────────────────────────────
    story.append(build_cat_header(
        "Intelligence — วิเคราะห์", "🎯",
        "Skills สำหรับวิเคราะห์คู่แข่ง monitor citations และ optimize per-platform",
        4, CAT_COLORS["Intelligence"], styles))
    story.append(Spacer(1, 5*mm))

    intel_skills = [
        (10, "geo-competitor", "Competitor Intelligence", "Competitive Analysis Agent",
         "วิเคราะห์คู่แข่งในอุตสาหกรรมเดียวกัน ตรวจสอบว่าใครถูก cite โดย AI บ้าง "
         "และ identify gaps ที่ client สามารถเข้าไป own ได้ รวมถึง content gaps "
         "ที่คู่แข่งยังไม่ได้ทำ",
         "identify competitors → analyze their GEO scores → map citation landscape → find gaps",
         "Client URL หรือ business type + location",
         "Top 5 competitors ranked by GEO score, gap analysis, opportunity matrix",
         "เมื่อเริ่ม engagement ใหม่ หรือ quarterly benchmark",
         "AI citation landscape เปลี่ยนเร็ว ควร run ทุก 3 เดือน"),

        (11, "geo-brand-mentions", "Brand Mentions Scanner", "Brand Authority Tracker",
         "สแกน brand presence ทั่ว platforms ที่ AI models ใช้ train และ reference "
         "เช่น Wikipedia, Wikidata, Reddit, news sites, industry publications "
         "และ social media เพื่อวัด brand authority",
         "search brand across platforms → analyze mention quality → score authority → identify gaps",
         "Brand name, website URL, location (optional)",
         "Brand mention score, platform coverage, authority gap report",
         "เมื่อ AI ไม่รู้จัก brand หรือ mention brand ผิดๆ",
         "Wikipedia presence เป็น strongest signal สำหรับ AI entity recognition"),

        (12, "geo-monitor", "GEO Citation Monitor", "AI Citation Tracking Agent",
         "Monitor ว่า AI systems (ChatGPT, Perplexity, Gemini) cite หรือกล่าวถึง "
         "client's business อย่างไร ทำ baseline → track changes → alert เมื่อมี "
         "significant changes",
         "simulate queries on AI platforms → extract citations → compare with baseline → generate report",
         "Business name, website, target queries to monitor",
         "Citation report: platforms, accuracy, sentiment, trends",
         "ใช้หลัง implementation เสร็จ เพื่อ track progress over time",
         "Perplexity citations correlate strongly กับ organic AI traffic"),

        (13, "geo-platform-optimizer", "Platform Optimizer", "AI Platform Specialist",
         "Optimize สำหรับแต่ละ AI platform ที่มี algorithm ต่างกัน: Google AI Overviews "
         "(ใช้ featured snippets), ChatGPT (ใช้ domain authority + recency), "
         "Perplexity (ใช้ source quality) และ Bing Copilot (ใช้ Bing index)",
         "analyze platform-specific signals → identify gaps per platform → generate targeted recommendations",
         "URL, target platforms (Google/ChatGPT/Perplexity/Gemini/Bing)",
         "Per-platform optimization checklist และ implementation priority",
         "เมื่อต้องการ optimize สำหรับ platform เฉพาะที่ target audience ใช้",
         "B2B audiences ใช้ Perplexity มากกว่า B2C ที่ใช้ Google AI Overviews"),
    ]

    for num, cmd, name_th, name_en, desc, how, inp, out, when, note in intel_skills:
        story.extend(build_skill_card(
            num, cmd, name_th, name_en, CAT_COLORS["Intelligence"],
            desc, how, inp, out, when, note, styles))

    story.append(PageBreak())

    # ── 8. WORKFLOW SKILLS ──────────────────────────────────────────────────────
    story.append(build_cat_header(
        "Workflow — จัดการ", "⚙️",
        "Skills สำหรับจัดการ process ตั้งแต่ client intake จนถึง PDF report delivery",
        5, CAT_COLORS["Workflow"], styles))
    story.append(Spacer(1, 5*mm))

    workflow_skills = [
        (14, "geo-onboarding", "Client Onboarding", "Client Intake Agent",
         "Skill แรกที่ใช้กับ client ใหม่ เก็บข้อมูลสำคัญทั้งหมดผ่าน structured interview: "
         "business type, target audience, competitors, goals, timeline "
         "และ สร้าง project setup",
         "ask structured questions → validate data → create client profile → setup project",
         "Client conversation / brief",
         "Client profile JSON, project setup, recommended audit scope",
         "เริ่มต้นทุก new engagement เสมอ",
         "ข้อมูลที่ดีตั้งแต่แรก ทำให้ทุก skill อื่นทำงานได้แม่นยำขึ้น 40%"),

        (15, "geo-rag", "RAG Knowledge Router", "Domain Knowledge Base",
         "Multi-domain RAG system ที่ detect business domain จาก URL หรือ description "
         "แล้ว load domain-specific knowledge base เพื่อให้ skill อื่นๆ "
         "ใช้ตาม context ที่ถูกต้อง รองรับ: Medical, Legal, Finance, Education, "
         "E-commerce, Real Estate, Restaurant, Tourism",
         "detect domain → load relevant knowledge → provide context to requesting skill",
         "URL หรือ business description",
         "Domain-appropriate terminology, compliance rules, industry best practices",
         "Automatic — ถูกเรียกโดย skills อื่น ไม่ต้อง invoke โดยตรง",
         "8 domains ที่รองรับครอบคลุม 80% ของ Thai business types"),

        (16, "geo-report", "GEO Report Generator", "Client Report Creator",
         "สร้าง comprehensive report ที่รวมผลลัพธ์จากทุก audit skills "
         "เป็น professional document พร้อมส่ง client "
         "มี executive summary, scores, findings, roadmap และ ROI projections",
         "aggregate all audit data → calculate overall score → write narrative → format report",
         "Audit results จาก geo-audit และ sub-skills",
         "Complete GEO Report (Markdown) พร้อม charts และ recommendations",
         "หลัง audit เสร็จสมบูรณ์ ก่อนส่งให้ client",
         "Report มี 3 ระดับ: Executive, Technical, และ Action Plan"),

        (17, "geo-report-pdf", "PDF Report Generator", "Professional PDF Creator",
         "Convert GEO report data เป็น professional PDF ด้วย ReportLab "
         "มี score gauges, brand colors, tables และ visual charts "
         "สร้าง PDF ที่ client นำไปใช้ใน boardroom ได้เลย",
         "load report data → apply design template → generate charts → render PDF",
         "GEO Report data (JSON หรือ Markdown)",
         "Professional PDF file พร้อม print หรือ email",
         "เป็น output สุดท้ายก่อนส่ง client",
         "ใช้ ReportLab v4.4.10 + Arial Unicode สำหรับ Thai font support"),

        (18, "geo-llmstxt", "LLMs.txt Generator", "AI Discovery File Creator",
         "สร้างและ analyze llms.txt file — emerging standard ที่ช่วยให้ "
         "AI systems เข้าใจ website structure และ content ได้ดีขึ้น "
         "เปรียบเหมือน robots.txt แต่สำหรับ LLMs โดยเฉพาะ",
         "analyze site structure → map key pages → generate llms.txt → validate format",
         "URL หรือ sitemap",
         "llms.txt file พร้อม deploy ที่ /llms.txt",
         "Setup ครั้งเดียวตอน implementation เริ่มต้น",
         "Anthropic, OpenAI และ Perplexity กำลัง adopt llms.txt standard"),
    ]

    for num, cmd, name_th, name_en, desc, how, inp, out, when, note in workflow_skills:
        story.extend(build_skill_card(
            num, cmd, name_th, name_en, CAT_COLORS["Workflow"],
            desc, how, inp, out, when, note, styles))

    story.append(PageBreak())

    # 9. Summary Table
    story.extend(build_summary_table(styles))

    # 10. Workflow Order
    story.extend(build_workflow(styles))

    # Build PDF
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    pdf_path = Path(output)
    size_kb = pdf_path.stat().st_size // 1024
    print(f"✅ PDF created: {output}")
    print(f"   Size: {size_kb} KB")
    print(f"   Pages: ~{len(story) // 10 + 5} pages")

if __name__ == "__main__":
    main()
