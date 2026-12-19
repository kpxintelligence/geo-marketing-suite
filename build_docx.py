#!/usr/bin/env python3
"""เอกสาร DOCX ระดับมืออาชีพ 2 ภาษา — บทความผ่าตัดลิ้นหัวใจ รพ.พญาไทศรีราชา"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm, Twips
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT       = "Tahoma"
ACCENT     = RGBColor(0xB3, 0x12, 0x2F)   # แดงเข้ม brand
ACCENT_DK  = RGBColor(0x7A, 0x0C, 0x20)
INK        = RGBColor(0x1A, 0x1A, 0x1A)
MUTED      = RGBColor(0x6B, 0x6B, 0x6B)
LIGHT      = RGBColor(0x9A, 0x9A, 0x9A)
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
SHADE_CALL = "FBE9EC"   # ชมพูอ่อน callout
SHADE_FAQ  = "F4F4F5"   # เทาอ่อน FAQ
SHADE_BAND = "B3122F"   # แถบสีปก
SHADE_CTA  = "FFFFFF"

doc = Document()

# ── ฟอนต์เริ่มต้น ──
normal = doc.styles["Normal"]
normal.font.name = FONT
normal.font.size = Pt(10.5)
normal.font.color.rgb = INK
normal.element.rPr.rFonts.set(qn("w:cs"), FONT)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
pf = normal.paragraph_format
pf.space_after = Pt(6); pf.line_spacing = 1.18

# ── margins ──
sec = doc.sections[0]
sec.top_margin = Cm(2.2); sec.bottom_margin = Cm(2.0)
sec.left_margin = Cm(2.4); sec.right_margin = Cm(2.4)

def _cs(run):
    rpr = run._element.get_or_add_rPr()
    rf = rpr.get_or_add_rFonts()
    rf.set(qn("w:cs"), FONT); rf.set(qn("w:ascii"), FONT); rf.set(qn("w:hAnsi"), FONT)

def _shade(el, hexcolor):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexcolor)
    el.append(shd)

def _bottom_border(p, color="B3122F", sz=18, space=6):
    ppr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single"); bottom.set(qn("w:sz"), str(sz))
    bottom.set(qn("w:space"), str(space)); bottom.set(qn("w:color"), color)
    pbdr.append(bottom); ppr.append(pbdr)

def _no_cell_margins_pad(cell, pad=120):
    tcPr = cell._tc.get_or_add_tcPr()
    m = OxmlElement("w:tcMar")
    for side in ("top","start","bottom","end"):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:w"), str(pad)); e.set(qn("w:type"), "dxa")
        m.append(e)
    tcPr.append(m)

def run(p, text, size=10.5, bold=False, italic=False, color=INK, spacing=None):
    r = p.add_run(text); r.bold = bold; r.italic = italic
    r.font.size = Pt(size); r.font.color.rgb = color
    if spacing is not None:
        rpr = r._element.get_or_add_rPr()
        sp = OxmlElement("w:spacing"); sp.set(qn("w:val"), str(spacing)); rpr.append(sp)
    _cs(r); return r

def para(text="", size=10.5, bold=False, italic=False, color=INK, after=6, before=0, align=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(before)
    if align is not None: p.alignment = align
    if text: run(p, text, size, bold, italic, color)
    return p

def h1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16); p.paragraph_format.space_after = Pt(10)
    run(p, text, size=17, bold=True, color=ACCENT)
    _bottom_border(p, sz=20, space=6)
    return p

def h2(text, num=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14); p.paragraph_format.space_after = Pt(5)
    if num: run(p, f"{num}  ", size=13, bold=True, color=LIGHT)
    run(p, text, size=13, bold=True, color=ACCENT_DK)
    return p

def bullet(text, size=10.5):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    run(p, text, size); return p

def callout(text, label):
    """กล่อง Quick Answer ไล่เฉดสี"""
    t = doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = t.rows[0].cells[0]
    _shade(cell._tc.get_or_add_tcPr(), SHADE_CALL)
    _no_cell_margins_pad(cell, 160)
    cell.width = Cm(16)
    p0 = cell.paragraphs[0]; p0.paragraph_format.space_after = Pt(2)
    run(p0, label, size=9.5, bold=True, color=ACCENT, spacing=20)
    p1 = cell.add_paragraph(); p1.paragraph_format.space_after = Pt(0)
    run(p1, text, size=10.5, italic=False, color=INK)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

def stat_row(items):
    """แถบสถิติ 3 ช่อง: [(ตัวเลข, คำอธิบาย), ...]"""
    t = doc.add_table(rows=1, cols=len(items)); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i,(num,desc) in enumerate(items):
        c = t.rows[0].cells[i]
        _shade(c._tc.get_or_add_tcPr(), SHADE_FAQ); _no_cell_margins_pad(c, 120)
        c.width = Cm(5.3)
        pn = c.paragraphs[0]; pn.alignment = WD_ALIGN_PARAGRAPH.CENTER; pn.paragraph_format.space_after = Pt(0)
        run(pn, num, size=18, bold=True, color=ACCENT)
        pd = c.add_paragraph(); pd.alignment = WD_ALIGN_PARAGRAPH.CENTER; pd.paragraph_format.space_after = Pt(0)
        run(pd, desc, size=8.5, color=MUTED)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

def contact_box(title, lines):
    t = doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"
    cell = t.rows[0].cells[0]; _no_cell_margins_pad(cell, 160); cell.width = Cm(16)
    p0 = cell.paragraphs[0]; p0.paragraph_format.space_after = Pt(4)
    run(p0, title, size=12, bold=True, color=ACCENT)
    for ln in lines:
        pp = cell.add_paragraph(); pp.paragraph_format.space_after = Pt(2)
        run(pp, "▸ ", size=10.5, bold=True, color=ACCENT)
        run(pp, ln, size=10.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

def faq_block(q, a):
    """กล่อง FAQ พื้นเทาอ่อน"""
    t = doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = t.rows[0].cells[0]
    _shade(cell._tc.get_or_add_tcPr(), SHADE_FAQ)
    _no_cell_margins_pad(cell, 140); cell.width = Cm(16)
    pq = cell.paragraphs[0]; pq.paragraph_format.space_after = Pt(2)
    run(pq, "Q  ", size=10.5, bold=True, color=ACCENT)
    run(pq, q, size=10.5, bold=True, color=INK)
    pa = cell.add_paragraph(); pa.paragraph_format.space_after = Pt(0)
    run(pa, "A  ", size=10.5, bold=True, color=MUTED)
    run(pa, a, size=10.5, color=INK)
    doc.add_paragraph().paragraph_format.space_after = Pt(3)

def page_number(p):
    fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = " PAGE "
    fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
    r = p.add_run(); r._r.append(fld1); r._r.append(instr); r._r.append(fld2)
    r.font.size = Pt(9); r.font.color.rgb = MUTED; _cs(r)

# ════════════════════ COVER PAGE ════════════════════
# แถบสีด้านบน
band = doc.add_table(rows=1, cols=1); band.alignment = WD_TABLE_ALIGNMENT.CENTER
bc = band.rows[0].cells[0]; _shade(bc._tc.get_or_add_tcPr(), SHADE_BAND)
_no_cell_margins_pad(bc, 200); bc.width = Cm(16.2)
bp = bc.paragraphs[0]; bp.alignment = WD_ALIGN_PARAGRAPH.CENTER; bp.paragraph_format.space_after = Pt(2)
run(bp, "โรงพยาบาลพญาไทศรีราชา", size=15, bold=True, color=WHITE, spacing=20)
bp2 = bc.add_paragraph(); bp2.alignment = WD_ALIGN_PARAGRAPH.CENTER; bp2.paragraph_format.space_after = Pt(0)
run(bp2, "PHYATHAI SRIRACHA HOSPITAL  ·  HEART CENTER", size=8.5, bold=False, color=WHITE, spacing=40)

for _ in range(5): doc.add_paragraph()

para("บทความให้ความรู้สุขภาพ", size=11, color=MUTED, align=WD_ALIGN_PARAGRAPH.CENTER, after=2)
tp = doc.add_paragraph(); tp.alignment = WD_ALIGN_PARAGRAPH.CENTER; tp.paragraph_format.space_after = Pt(4)
run(tp, "ผ่าตัดลิ้นหัวใจ", size=30, bold=True, color=ACCENT)
sp = doc.add_paragraph(); sp.alignment = WD_ALIGN_PARAGRAPH.CENTER; sp.paragraph_format.space_after = Pt(2)
run(sp, "รักษาโรคลิ้นหัวใจอย่างไร และเมื่อไหร่ต้องผ่าตัด", size=14, color=INK)
ep = doc.add_paragraph(); ep.alignment = WD_ALIGN_PARAGRAPH.CENTER
run(ep, "Heart Valve Surgery — Treatment & When It Is Needed", size=11, italic=True, color=MUTED)

for _ in range(8): doc.add_paragraph()

# กล่องข้อมูลเอกสารที่ปก
info = doc.add_table(rows=3, cols=2); info.alignment = WD_TABLE_ALIGNMENT.CENTER
info_rows = [("ประเภทเอกสาร","บทความ SEO + GEO (ไทย / อังกฤษ)"),
             ("เวอร์ชัน","2.0"),
             ("วันที่","18 มิถุนายน 2026")]
for i,(k,v) in enumerate(info_rows):
    c0 = info.rows[i].cells[0]; c1 = info.rows[i].cells[1]
    c0.width = Cm(4); c1.width = Cm(9)
    _no_cell_margins_pad(c0, 60); _no_cell_margins_pad(c1, 60)
    run(c0.paragraphs[0], k, size=9.5, bold=True, color=ACCENT)
    run(c1.paragraphs[0], v, size=9.5, color=INK)

doc.add_page_break()

# ════════════════════ HEADER / FOOTER ════════════════════
section = doc.sections[0]
hdr = section.header.paragraphs[0]
hdr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
run(hdr, "โรงพยาบาลพญาไทศรีราชา · Heart Center", size=8.5, color=LIGHT)
_bottom_border(hdr, color="D9A6AF", sz=6, space=2)

ftr = section.footer.paragraphs[0]
ftr.alignment = WD_ALIGN_PARAGRAPH.CENTER
run(ftr, "ผ่าตัดลิ้นหัวใจ — เอกสารให้ความรู้สุขภาพ   |   หน้า ", size=9, color=MUTED)
page_number(ftr)

# ════════════════════ PART 1 — ภาษาไทย ════════════════════
lang = doc.add_paragraph(); lang.paragraph_format.space_after = Pt(2)
run(lang, "ฉบับภาษาไทย", size=10, bold=True, color=LIGHT, spacing=40)

h1("ผ่าตัดลิ้นหัวใจ รักษาโรคลิ้นหัวใจอย่างไร และเมื่อไหร่ต้องผ่าตัด")
callout("โรคลิ้นหัวใจที่พบบ่อยคือ ลิ้นหัวใจรั่ว และ ลิ้นหัวใจตีบ ระยะแรกมักไม่มีอาการและแพทย์จะติดตามอาการเป็นระยะ แต่เมื่อลิ้นหัวใจผิดปกติระดับรุนแรงร่วมกับมีอาการ เช่น เหนื่อยง่าย หายใจลำบาก หรือเป็นลม แพทย์อาจพิจารณาการผ่าตัดลิ้นหัวใจเพื่อซ่อมหรือเปลี่ยนลิ้นหัวใจ ทั้งแบบผ่าเปิดและแบบผ่านสายสวน (TAVI) ช่วยให้เลือดไหลเวียนกลับมาใกล้เคียงปกติ", "สรุปสั้น")
para("โรคลิ้นหัวใจ (Heart Valve Disease) เป็นภาวะที่ลิ้นหัวใจทำงานผิดปกติ ทำให้เลือดไหลผ่านหัวใจไม่เป็นไปตามปกติ แม้ในระยะแรกอาจยังไม่มีอาการชัดเจน แต่เมื่อโรครุนแรงขึ้นอาจส่งผลต่อการทำงานของหัวใจและการใช้ชีวิตในระยะยาว")
stat_row([("4", "ลิ้นหัวใจในร่างกาย"), ("2", "ภาวะหลัก: รั่ว / ตีบ"), ("6–8", "สัปดาห์ ฟื้นตัวทั่วไป")])

h2("สัญญาณเตือนโรคลิ้นหัวใจที่ไม่ควรมองข้าม", "01")
for x in ["เหนื่อยง่ายกว่าปกติ","หายใจไม่อิ่ม โดยเฉพาะเวลาออกแรง","เจ็บแน่นหน้าอก","ใจสั่น หรือหัวใจเต้นผิดจังหวะ","เวียนศีรษะ หน้ามืด หรือเป็นลม"]:
    bullet(x)

h2("สาเหตุของโรคลิ้นหัวใจ", "02")
para("โรคลิ้นหัวใจเกิดได้จากหลายสาเหตุ ซึ่งมีผลต่อแนวทางการรักษาที่แพทย์เลือกใช้ สาเหตุที่พบบ่อย ได้แก่:")
for x in ["ความเสื่อมตามอายุ — ลิ้นหัวใจหนาตัวหรือมีหินปูนเกาะ พบมากขึ้นในผู้สูงอายุ",
          "โรคลิ้นหัวใจรูมาติก — ผลตามหลังการติดเชื้อคออักเสบจากแบคทีเรียที่ไม่ได้รักษา",
          "ความผิดปกติแต่กำเนิด — เช่น ลิ้นหัวใจเอออร์ติกชนิด 2 แผ่น (Bicuspid)",
          "การติดเชื้อที่ลิ้นหัวใจ (Infective Endocarditis)",
          "ภาวะหลังกล้ามเนื้อหัวใจขาดเลือด ที่ส่งผลต่อการทำงานของลิ้นหัวใจ"]:
    bullet(x)

h2("โรคลิ้นหัวใจแบบไหนที่อาจจำเป็นต้องผ่าตัด", "03")
for x in ["ลิ้นหัวใจรั่ว หรือลิ้นหัวใจตีบในระดับรุนแรง","มีอาการชัดเจน เช่น เหนื่อยง่าย หายใจลำบาก เจ็บหน้าอก","การทำงานของหัวใจเริ่มลดลง","ห้องหัวใจขยายตัวจากการทำงานหนัก"]:
    bullet(x)

h2("ลิ้นหัวใจรั่ว รักษาอย่างไร", "04")
para("ลิ้นหัวใจรั่ว (Valve Regurgitation) คือ ภาวะที่ลิ้นหัวใจปิดไม่สนิท ทำให้เลือดไหลย้อนกลับ ระยะไม่รุนแรงแพทย์จะติดตามอาการและตรวจหัวใจเป็นระยะ ส่วนระยะที่มีอาการและเริ่มรุนแรง แพทย์อาจใช้ยาเพื่อลดภาระการทำงานของหัวใจ และพิจารณาซ่อมหรือผ่าตัดลิ้นหัวใจ")

h2("ลิ้นหัวใจตีบ รักษาอย่างไร", "05")
para("ลิ้นหัวใจตีบ (Valve Stenosis) คือ ภาวะที่ลิ้นหัวใจเปิดได้ไม่เต็มที่ ทำให้เลือดไหลผ่านได้ยาก หากยังไม่มีอาการแพทย์จะติดตามอาการเป็นระยะ แต่หากเริ่มมีอาการ เช่น เหนื่อย เจ็บหน้าอก หรือเป็นลม อาจต้องพิจารณาการผ่าตัดหรือเปลี่ยนลิ้นหัวใจ")

h2("การตรวจวินิจฉัยโรคลิ้นหัวใจ", "06")
para("การวินิจฉัยที่แม่นยำช่วยให้แพทย์เลือกแนวทางรักษาที่เหมาะสม โดยทั่วไปประกอบด้วย:")
for x in ["การตรวจหัวใจด้วยคลื่นเสียงสะท้อน (Echocardiogram) — เครื่องมือหลักในการดูการทำงานของลิ้นหัวใจ",
          "การตรวจคลื่นไฟฟ้าหัวใจ (EKG) เพื่อดูจังหวะการเต้นของหัวใจ",
          "การเอกซเรย์ทรวงอก เพื่อดูขนาดหัวใจ",
          "การตรวจเพิ่มเติม เช่น CT หัวใจ หรือการสวนหัวใจ ในบางราย"]:
    bullet(x)

h2("การผ่าตัดลิ้นหัวใจคืออะไร (Open Heart Surgery)", "07")
para("การผ่าตัดลิ้นหัวใจแบบเปิด เป็นวิธีรักษาสำคัญในผู้ป่วยโรคลิ้นหัวใจที่มีความรุนแรง โดยศัลยแพทย์หัวใจจะทำการซ่อมลิ้นหัวใจ (Valve Repair) หรือเปลี่ยนลิ้นหัวใจใหม่ (Valve Replacement) เพื่อให้การไหลเวียนเลือดกลับมาใกล้เคียงปกติ และช่วยลดภาระการทำงานของหัวใจในระยะยาว")
para("กรณีเปลี่ยนลิ้นหัวใจ มีลิ้นหัวใจเทียม 2 ชนิดหลัก ซึ่งแพทย์จะเลือกตามอายุและสภาพร่างกายของผู้ป่วย:")
for x in ["ลิ้นหัวใจชนิดโลหะ (Mechanical) — ทนทาน อายุการใช้งานยาว แต่ต้องรับประทานยาละลายลิ่มเลือดต่อเนื่อง",
          "ลิ้นหัวใจชนิดเนื้อเยื่อ (Bioprosthetic) — ไม่ต้องกินยาละลายลิ่มเลือดระยะยาว แต่โดยทั่วไปมีอายุการใช้งานประมาณ 10–15 ปี"]:
    bullet(x)

h2("ทางเลือกที่ไม่ต้องผ่าตัดเปิดหน้าอก (TAVI / MICS)", "08")
para("ปัจจุบันมีทางเลือกที่บาดแผลเล็กลงสำหรับผู้ป่วยบางราย โดยแพทย์เป็นผู้ประเมินความเหมาะสม:")
for x in ["TAVI (การเปลี่ยนลิ้นหัวใจเอออร์ติกผ่านสายสวน) — ใส่ลิ้นหัวใจใหม่ผ่านสายสวนทางขาหนีบ โดยไม่ต้องผ่าเปิดหน้าอก เหมาะกับผู้สูงอายุหรือผู้ที่มีความเสี่ยงสูงต่อการผ่าตัดแบบเปิด",
          "การผ่าตัดหัวใจแผลเล็ก (MICS) — ผ่าตัดผ่านแผลขนาดเล็กลง ช่วยให้ฟื้นตัวเร็วขึ้นในผู้ป่วยที่เหมาะสม"]:
    bullet(x)
para("การจะใช้วิธีใดขึ้นอยู่กับชนิดและความรุนแรงของโรคลิ้นหัวใจ อายุ และสุขภาพโดยรวม ซึ่งแพทย์เฉพาะทางจะประเมินเป็นรายบุคคล", color=MUTED, size=10)

h2("การฟื้นตัวหลังผ่าตัดลิ้นหัวใจ", "09")
para("ระยะเวลาฟื้นตัวแตกต่างกันในแต่ละบุคคล ขึ้นอยู่กับวิธีผ่าตัด อายุ และสุขภาพโดยรวม โดยทั่วไป:")
for x in ["พักฟื้นในโรงพยาบาลประมาณ 5–7 วัน (รวมการดูแลใกล้ชิดในห้อง ICU ช่วงแรก)",
          "กลับสู่กิจวัตรประจำวันได้ภายในประมาณ 6–8 สัปดาห์ สำหรับการผ่าตัดแบบเปิด",
          "การทำกายภาพบำบัดหัวใจ (Cardiac Rehabilitation) ช่วยให้ฟื้นตัวได้ดีและปลอดภัยขึ้น",
          "ต้องมาตรวจติดตามตามนัดอย่างสม่ำเสมอ และปรับพฤติกรรมตามคำแนะนำของแพทย์"]:
    bullet(x)
para("ตัวเลขข้างต้นเป็นค่าโดยทั่วไป อาจแตกต่างในผู้ป่วยแต่ละราย โปรดปฏิบัติตามคำแนะนำของแพทย์ผู้ดูแล", italic=True, color=LIGHT, size=9)

h2("ดูแลผู้ป่วยโรคลิ้นหัวใจที่ พญาไทศรีราชา", "10")
para("ที่โรงพยาบาลพญาไทศรีราชา เรามีความพร้อมในการดูแลผู้ป่วยโรคลิ้นหัวใจ โดยทีมแพทย์เฉพาะทางด้านโรคหัวใจและศัลยแพทย์หัวใจ ครอบคลุมตั้งแต่การตรวจวินิจฉัย การติดตามอาการ การรักษาด้วยยา ไปจนถึงการผ่าตัดหัวใจแบบเปิดและทางเลือกผ่านสายสวน")
para("[ทีมแพทย์หัวใจ: ระบุชื่อศัลยแพทย์หัวใจ + วุฒิเฉพาะทาง + จำนวนเคสผ่าตัด | เทคโนโลยี/เครื่องมือหัวใจที่ รพ. มี]", italic=True, color=LIGHT, size=9.5)
contact_box("ติดต่อ ศูนย์หัวใจ พญาไทศรีราชา",
            ["โทร: [เบอร์ศูนย์หัวใจ / Call Center]",
             "LINE: [@LINE Official Account]",
             "นัดหมายแพทย์หัวใจออนไลน์: [ลิงก์ปุ่มจองนัด]",
             "สอบถามข้อมูลเพิ่มเติม: [ช่องทางติดต่อ]"])

h2("สรุป", "11")
para("โรคลิ้นหัวใจ โดยเฉพาะลิ้นหัวใจรั่วและลิ้นหัวใจตีบ อาจไม่แสดงอาการในระยะแรก แต่หากปล่อยไว้อาจส่งผลต่อหัวใจในระยะยาว การรักษามีหลายแนวทาง ตั้งแต่การติดตามอาการ การใช้ยา ไปจนถึงการผ่าตัดซ่อมหรือเปลี่ยนลิ้นหัวใจ ทั้งแบบผ่าเปิดและผ่านสายสวน การตรวจและวางแผนรักษาอย่างเหมาะสมตั้งแต่ระยะแรก จะช่วยลดความเสี่ยงของภาวะแทรกซ้อนและช่วยให้กลับมาใช้ชีวิตได้ใกล้เคียงปกติ")

h2("คำถามที่พบบ่อย (FAQ)", "12")
faq_th = [
 ("โรคลิ้นหัวใจจำเป็นต้องผ่าตัดทุกคนไหม","ไม่จำเป็น ขึ้นอยู่กับความรุนแรงของโรคและอาการของผู้ป่วยแต่ละราย ระยะไม่รุนแรงแพทย์มักติดตามอาการและรักษาด้วยยา การผ่าตัดจะพิจารณาเมื่อโรครุนแรงหรือมีอาการชัดเจน"),
 ("ผ่าตัดลิ้นหัวใจอันตรายไหม","เป็นการผ่าตัดใหญ่ที่มีความเสี่ยง แต่การประเมินโดยแพทย์เฉพาะทางและการใช้เทคโนโลยีที่เหมาะสมช่วยลดความเสี่ยงได้ แพทย์จะอธิบายความเสี่ยงและประโยชน์เฉพาะรายก่อนตัดสินใจ"),
 ("หลังผ่าตัดลิ้นหัวใจใช้เวลาฟื้นตัวนานไหม","ระยะเวลาฟื้นตัวแตกต่างกันในแต่ละคน โดยทั่วไปพักฟื้นในโรงพยาบาลประมาณ 5–7 วัน และกลับสู่กิจวัตรประจำวันได้ภายในประมาณ 6–8 สัปดาห์สำหรับการผ่าตัดแบบเปิด พร้อมติดตามอาการตามนัดอย่างต่อเนื่อง"),
 ("เปลี่ยนลิ้นหัวใจโดยไม่ต้องผ่าเปิดหน้าอกได้ไหม","ในผู้ป่วยบางราย โดยเฉพาะลิ้นหัวใจเอออร์ติกตีบ อาจใช้วิธี TAVI คือการเปลี่ยนลิ้นหัวใจผ่านสายสวนทางขาหนีบโดยไม่ต้องผ่าเปิดหน้าอก เหมาะกับผู้สูงอายุหรือผู้ที่มีความเสี่ยงสูง โดยแพทย์เป็นผู้ประเมินความเหมาะสม"),
 ("ลิ้นหัวใจเทียมแบบโลหะกับเนื้อเยื่อ เลือกแบบไหนดี","ลิ้นหัวใจโลหะทนทานและอายุใช้งานยาว แต่ต้องกินยาละลายลิ่มเลือดต่อเนื่อง ส่วนลิ้นหัวใจเนื้อเยื่อไม่ต้องกินยาระยะยาวแต่โดยทั่วไปมีอายุใช้งานประมาณ 10–15 ปี แพทย์จะเลือกตามอายุและสุขภาพของผู้ป่วยแต่ละราย"),
 ("ค่าผ่าตัดลิ้นหัวใจประมาณเท่าไร","ค่าใช้จ่ายขึ้นอยู่กับวิธีผ่าตัด (ซ่อม เปลี่ยน หรือ TAVI) ชนิดลิ้นหัวใจที่ใช้ และระยะเวลานอนโรงพยาบาล สามารถสอบถามประเมินค่าใช้จ่ายเบื้องต้นและแพ็กเกจกับศูนย์หัวใจได้โดยตรง [ช่วงราคาเริ่มต้น: ระบุโดย รพ.]"),
 ("ผ่าตัดลิ้นหัวใจใช้สิทธิประกัน/ประกันสังคมได้ไหม","สามารถสอบถามเรื่องสิทธิการรักษา ประกันสุขภาพ และเงื่อนไขความคุ้มครองกับเจ้าหน้าที่ของโรงพยาบาลก่อนเข้ารับการรักษา เพื่อวางแผนค่าใช้จ่ายล่วงหน้า"),
]
for q,a in faq_th: faq_block(q,a)

para("บทความนี้ให้ข้อมูลเพื่อความเข้าใจเบื้องต้นเท่านั้น ไม่สามารถใช้แทนการวินิจฉัยหรือคำแนะนำจากแพทย์ ควรปรึกษาแพทย์เฉพาะทางเพื่อรับการประเมินที่เหมาะสมกับแต่ละบุคคล",
     italic=True, color=LIGHT, size=9, before=8)

# ════════════════════ PART 2 — ENGLISH ════════════════════
doc.add_page_break()
lang = doc.add_paragraph(); lang.paragraph_format.space_after = Pt(2)
run(lang, "ENGLISH VERSION", size=10, bold=True, color=LIGHT, spacing=40)

h1("Heart Valve Surgery: Treatment & When It Is Needed")
callout("The most common heart valve conditions are valve regurgitation (a leaky valve) and valve stenosis (a narrowed valve). In early stages they often cause no symptoms and are monitored over time, but when the valve is severely affected and symptoms appear — such as fatigue, shortness of breath, or fainting — a doctor may consider heart valve surgery to repair or replace the valve, either through open surgery or via a catheter (TAVI), restoring near-normal blood flow.", "QUICK ANSWER")
para("Heart valve disease is a condition in which a heart valve does not function normally, disrupting blood flow through the heart. Although it may cause no clear symptoms at first, as it progresses it can affect heart function and quality of life over the long term.")
stat_row([("4", "valves in the heart"), ("2", "main types: leak / stenosis"), ("6–8", "weeks typical recovery")])

h2("Warning Signs You Should Not Ignore", "01")
for x in ["Tiring more easily than usual","Shortness of breath, especially during exertion","Chest tightness or pain","Palpitations or irregular heartbeat","Dizziness, light-headedness, or fainting"]:
    bullet(x)

h2("What Causes Heart Valve Disease", "02")
para("Heart valve disease can arise from several causes, which influence the treatment approach. Common causes include:")
for x in ["Age-related degeneration — valve thickening or calcification, more common in older adults",
          "Rheumatic heart disease — following untreated streptococcal throat infection",
          "Congenital conditions — such as a bicuspid aortic valve",
          "Infective endocarditis (infection of the valve)",
          "Damage following a heart attack that affects valve function"]:
    bullet(x)

h2("When Valve Disease May Require Surgery", "03")
for x in ["Severe valve regurgitation or stenosis","Clear symptoms such as fatigue, breathlessness, or chest pain","Declining heart function","An enlarged heart chamber from overwork"]:
    bullet(x)

h2("How a Leaky Valve (Regurgitation) Is Treated", "04")
para("Valve regurgitation means the valve does not close completely, allowing blood to leak backward. Mild cases are monitored with periodic heart checks, while symptomatic or worsening cases may be managed with medication to reduce the heart's workload, and with valve repair or surgery when appropriate.")

h2("How a Narrowed Valve (Stenosis) Is Treated", "05")
para("Valve stenosis means the valve cannot open fully, making it harder for blood to pass through. When there are no symptoms, the condition is monitored over time; once symptoms such as fatigue, chest pain, or fainting appear, valve surgery or replacement may be considered.")

h2("How Heart Valve Disease Is Diagnosed", "06")
para("Accurate diagnosis helps the doctor choose the right treatment. It generally includes:")
for x in ["Echocardiogram — the primary tool for assessing valve function",
          "Electrocardiogram (EKG) to check heart rhythm",
          "Chest X-ray to assess heart size",
          "Additional tests such as cardiac CT or catheterization in some cases"]:
    bullet(x)

h2("What Is Heart Valve Surgery (Open Heart Surgery)?", "07")
para("Open heart surgery is a key treatment for patients with severe valve disease. A cardiac surgeon repairs the existing valve (valve repair) or replaces it with a new one (valve replacement) to restore near-normal blood circulation and reduce the heart's long-term workload.")
para("For valve replacement, there are two main types of prosthetic valve, chosen according to the patient's age and overall health:")
for x in ["Mechanical valve — durable and long-lasting, but requires lifelong blood-thinning medication",
          "Bioprosthetic (tissue) valve — no long-term blood thinners required, but typically lasts about 10–15 years"]:
    bullet(x)

h2("Less-Invasive Options (TAVI / MICS)", "08")
para("Lower-impact options are now available for selected patients, as assessed by the doctor:")
for x in ["TAVI (Transcatheter Aortic Valve Implantation) — a new valve is placed via a catheter through the groin, without opening the chest; suitable for older patients or those at high surgical risk",
          "Minimally Invasive Cardiac Surgery (MICS) — performed through a smaller incision, supporting faster recovery in suitable patients"]:
    bullet(x)
para("Which method is used depends on the type and severity of valve disease, age, and overall health, assessed individually by a specialist.", color=MUTED, size=10)

h2("Recovery After Heart Valve Surgery", "09")
para("Recovery time varies by individual, depending on the procedure, age, and overall health. In general:")
for x in ["A hospital stay of about 5–7 days, including close monitoring in the ICU initially",
          "Return to daily activities within about 6–8 weeks for open surgery",
          "Cardiac rehabilitation supports a better and safer recovery",
          "Regular follow-up visits and lifestyle adjustments as advised by the doctor"]:
    bullet(x)
para("These figures are general averages and may differ between patients. Please follow your treating physician's guidance.", italic=True, color=LIGHT, size=9)

h2("Heart Valve Care at Phyathai Sriracha", "10")
para("At Phyathai Sriracha Hospital, our cardiology and cardiac surgery team is ready to care for patients with heart valve disease — from diagnosis and monitoring to medication, open heart surgery, and transcatheter options.")
para("[Cardiac team: insert surgeon name, sub-specialty credentials, case volume | cardiac technology available]", italic=True, color=LIGHT, size=9.5)
contact_box("Contact — Heart Center, Phyathai Sriracha",
            ["Phone: [Heart Center / Call Center]",
             "LINE: [@LINE Official Account]",
             "Book a cardiologist online: [appointment link]",
             "More information: [contact channel]"])

h2("Summary", "11")
para("Heart valve disease — especially regurgitation and stenosis — may show no symptoms early on, but left untreated it can affect the heart over time. Treatment ranges from monitoring and medication to valve repair or replacement, by open surgery or catheter. Timely assessment and treatment planning help reduce the risk of complications and support a return to near-normal life.")

h2("Frequently Asked Questions (FAQ)", "12")
faq_en = [
 ("Does everyone with heart valve disease need surgery?","No. Treatment depends on the severity of the disease and each patient's symptoms. Mild cases are usually monitored and treated with medication, while surgery is considered when the disease is severe or symptoms are clear."),
 ("Is heart valve surgery dangerous?","It is major surgery and carries risks, but careful assessment by specialists and appropriate technology help reduce them. Your doctor will explain the individual risks and benefits before any decision."),
 ("How long is recovery after heart valve surgery?","Recovery time varies by individual. In general, patients stay in hospital about 5–7 days and return to daily activities within about 6–8 weeks for open surgery, with continued follow-up as scheduled."),
 ("Can a valve be replaced without open-heart surgery?","In selected patients, especially with aortic stenosis, TAVI may be used — replacing the valve via a catheter through the groin without opening the chest. It suits older or high-risk patients, as assessed by the doctor."),
 ("Mechanical or tissue valve — which is better?","A mechanical valve is durable and long-lasting but requires lifelong blood thinners, while a tissue valve needs no long-term blood thinners but typically lasts about 10–15 years. The doctor chooses based on the patient's age and health."),
 ("How much does heart valve surgery cost?","Cost depends on the procedure (repair, replacement, or TAVI), the type of valve used, and length of hospital stay. You can request a preliminary estimate directly from the Heart Center. [Starting price: to be specified by the hospital]"),
 ("Can insurance or social security cover heart valve surgery?","You can ask hospital staff about treatment rights, health insurance, and coverage conditions before admission, so you can plan costs in advance."),
]
for q,a in faq_en: faq_block(q,a)

para("This article is for general understanding only and is not a substitute for medical diagnosis or advice. Please consult a specialist for an assessment suited to your individual condition.",
     italic=True, color=LIGHT, size=9, before=8)

doc.save("Phyathai-Sriracha-Heart-Valve-Surgery-TH-EN.docx")
print("saved")
