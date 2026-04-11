---
name: business-plan-suite
description: "สร้าง Business Plan, Financial Model, Pitch Deck ครบวงจร สำหรับทุกอุตสาหกรรม ใช้ skill นี้เมื่อ: /biz-plan, business plan, แผนธุรกิจ, feasibility, financial model, pitch deck, แผนการเงิน, นักลงทุน, investor deck, extract data, สกัดข้อมูล"
---

# Business Plan Suite — Full Business Plan & Financial Feasibility Generator

สร้าง Business Plan, Financial Model, Pitch Deck ครบวงจร สำหรับทุกอุตสาหกรรม

ใช้ skill นี้เมื่อผู้ใช้พิมพ์: /biz-plan, business plan, แผนธุรกิจ, feasibility, financial model, pitch deck, แผนการเงิน, นักลงทุน, investor deck

## Commands

| Command | Description |
|---------|------------|
| `/biz-plan new` | สร้างทั้งหมด: Business Plan + Financial Model + Pitch Deck |
| `/biz-plan financial` | สร้างเฉพาะ Financial Model (Excel) |
| `/biz-plan pitch` | สร้างเฉพาะ Pitch Deck (PPTX) |
| `/biz-plan simulate` | รัน What-if Simulation บน financial model ที่มีอยู่ |
| `/biz-plan benchmark` | ตรวจสอบตัวเลขเทียบ industry benchmark |
| `/biz-plan documents` | สร้างเฉพาะ Business Plan document (DOCX) |
| `/biz-plan extract` | อ่านไฟล์ทั้งหมดในโฟลเดอร์ → สกัดข้อมูลธุรกิจ → สรุปเป็น structured brief |

## Phase 0: Document Extraction (เมื่อใช้ `/biz-plan extract` หรือเป็นส่วนแรกของ `/biz-plan new`)

### วิธีทำงาน

1. **Scan โฟลเดอร์** — หา PDF, images, Excel, Word, quotations ทั้งหมด
2. **แบ่งไฟล์เป็นกลุ่ม** ตามประเภท:
   - `legal`: ใบจดทะเบียน, ใบอนุญาต, สัญญา, หนังสือรับรอง
   - `financial`: ใบเสนอราคา, งบการเงิน, quotation, budget
   - `design`: แบบอาคาร, floor plan, perspective, รูปภาพ
   - `operational`: แผนผัง, staffing, equipment list
   - `market`: ข้อมูลตลาด, คู่แข่ง, demographics

3. **ใช้ parallel agents** (via `oh-my-claudecode:sciomc` ถ้า files > 5) อ่านแต่ละกลุ่มพร้อมกัน:
   - Agent 1: อ่าน legal docs → สกัด entity info, permits, timeline
   - Agent 2: อ่าน financial docs → สกัด investment, costs, revenue assumptions
   - Agent 3: อ่าน design docs → สกัด building specs, capacity, layout
   - Agent 4: อ่าน operational docs → สกัด staffing, equipment, processes

4. **Synthesize** ทุก agent output เป็น **Business Data Brief** ที่มีโครงสร้าง:

```markdown
# BUSINESS DATA BRIEF — [Company Name]
## Extracted: [date] from [N] documents

### ENTITY
- Legal name, registration, tax ID, address, contacts
- Legal structure, special status (tax-exempt, BOI, etc.)
- Board/founders

### FACILITY
- Location, land area, building specs
- Floor layout, capacity (beds/seats/units)
- Key features

### INVESTMENT
- Construction/setup cost
- Equipment budget (with breakdown)
- IT, furniture, pre-opening
- Total investment

### FINANCIALS
- Revenue model & unit prices
- Known costs & quotes
- Funding sources identified

### REGULATORY
- Permits obtained (with dates)
- Permits pending
- Compliance status

### TIMELINE
- Key milestones (past & planned)

### GAPS — ข้อมูลที่ยังขาด
- [ ] Revenue assumptions (unit prices)
- [ ] Staffing plan & salaries
- [ ] Market data (competitors, demographics)
- [ ] Funding commitments (confirmed vs. target)
```

5. **ถามผู้ใช้เฉพาะ GAPS** — ข้อมูลที่สกัดไม่ได้จากเอกสาร

### เมื่อไหร่ใช้ sciomc vs ทำเอง

- **Files ≤ 5** → อ่านเอง (parallel Read tools)
- **Files > 5** → ใช้ `oh-my-claudecode:sciomc` orchestrate parallel agents
- **Files > 15** → ใช้ sciomc + แบ่ง batch ทีละ 5-8 files

## Workflow

### Phase 1: Data Collection (ถามผู้ใช้)

ถามข้อมูลแบบ interactive ตามลำดับนี้:

**1. Business Overview**
- ชื่อธุรกิจ / Company name
- ประเภทธุรกิจ / Industry (hospital, restaurant, tech, real estate, etc.)
- Location / ที่ตั้ง
- Legal structure (บริษัท, มูลนิธิ, ห้างหุ้นส่วน)
- Stage (idea, pre-revenue, operating, expansion)

**2. Source Documents**
- ขอไฟล์ที่มี: PDF, images, floor plans, quotations, permits, etc.
- อ่านและสกัดข้อมูลจากทุกไฟล์ที่ได้รับ

**3. Financial Parameters**
- Total investment budget
- Funding sources (equity, debt, grants, donations)
- Revenue model (subscription, per-unit, fee-for-service, etc.)
- Key revenue drivers and unit prices
- Staffing plan and salary ranges
- Major CapEx items

**4. Market Context**
- Target customers / patient segments
- Geographic service area
- Known competitors
- Regulatory requirements

ถ้าผู้ใช้ให้ข้อมูลมาหมดแล้ว (เช่นมีไฟล์ครบ) ข้ามไปสกัดข้อมูลจากไฟล์โดยตรง ไม่ต้องถามซ้ำ

### Phase 2: Market Research

ใช้ WebSearch เพื่อหา:
- Industry market size & CAGR
- Target area demographics & population
- Competitive landscape
- Regulatory environment
- Industry benchmarks

อ่าน `references/industry-benchmarks.md` เพื่อ validate ตัวเลข

### Phase 3: Financial Modeling

อ่าน `references/financial-models.md` สำหรับสูตรคำนวณ

**สร้าง Excel Financial Model** ด้วย openpyxl (ห้ามใช้ memento skills):
1. **Assumptions** — ตัวแปรทั้งหมดอยู่ที่เดียว, สีน้ำเงิน=input, เหลือง=editable
2. **Revenue Model** — formula-driven จาก Assumptions, stacked bar chart
3. **Income Statement** — linked to Revenue + Assumptions, line chart
4. **Cash Flow** — FCF + cumulative, combo chart (bar+line)
5. **Dashboard** — Key metrics linked to all sheets
6. **CapEx/Equipment** — detailed budget with SUM formulas
7. **Sensitivity** — 6+ scenarios
8. **Staffing** — headcount × salary × 12 formulas
9. **Benchmarks** — compare vs industry standards

**Design Rules:**
- ใช้ formulas ทุกที่ที่ทำได้ (ไม่ hardcode)
- Blue font (#0000FF) + Yellow fill (#FFF9C4) = editable inputs
- Dark green (#006633) white text = headers
- Alternating row shading (#F0F7F0)
- Red conditional formatting for negative numbers
- Charts ทุก sheet หลัก (Revenue, P&L, Cash Flow)
- Recalculate with: `python3 ~/.claude/skills/memento-xlsx/scripts/recalc.py "[file]" 30`

### Phase 4: Financial Simulation

อ่าน `references/simulation-models.md` สำหรับ models

รัน simulation เทียบกับ benchmarks จาก `references/industry-benchmarks.md`:
- ถ้า Revenue/Unit สูงกว่า benchmark → flag & suggest adjustment
- ถ้า Staff ratio ต่ำกว่า → flag & calculate realistic staffing
- ถ้า Margin สูงเกินจริง → flag & show realistic range

แสดงผลเป็น ASCII box format:
```
╔══════════════════════════════════════════════╗
║  SCENARIO: [name]                            ║
╠══════════════════════════════════════════════╣
║  Current → Projected                         ║
║  Revenue:     ฿XXM → ฿XXM (+XX%)            ║
║  Net Income:  ฿XXM → ฿XXM (+XX%)            ║
║  ROI:         XX%                            ║
║  Risk Level:  LOW / MEDIUM / HIGH            ║
╚══════════════════════════════════════════════╝
```

### Phase 5: Document Generation

**Business Plan DOCX** ด้วย python-docx (ห้ามใช้ memento skills):

12 sections standard:
1. Executive Summary
2. Company/Organization Overview
3. Vision, Mission & Values
4. Market Analysis (with SWOT)
5. Products/Services & Facility Plan
6. Organizational Structure & Staffing
7. Marketing & Customer Acquisition Strategy
8. Operational Plan
9. Financial Feasibility Study (10-year projections)
10. Risk Analysis & Mitigation
11. Implementation Timeline
12. Appendices

**Formatting:**
- Brand color for headings (ask user or default dark green #006633)
- Professional title page
- Styled tables with alternating rows
- Page numbers in footer
- Page breaks between major sections

**Pitch Deck PPTX** ด้วย python-pptx (ห้ามใช้ memento skills):

12-15 slides:
1. Title slide (company name + tagline)
2. The Problem
3. The Solution
4. Market Opportunity (TAM/SAM/SOM)
5. Business Model (revenue streams)
6. Traction / Proof of Concept
7. Competitive Advantage
8. Financial Projections (key charts)
9. Funding Ask & Use of Funds
10. Team
11. Risk & Mitigation
12. Timeline / Milestones
13. Social Impact (for non-profits)
14. Contact / Call to Action

### Phase 6: Validation & Delivery

1. ตรวจสอบ Excel: recalculate formulas, 0 errors
2. ตรวจสอบ DOCX: ตัวเลขตรงกับ Excel
3. ตรวจสอบ Benchmarks: flag ตัวเลขที่ผิดปกติ
4. สรุปไฟล์ที่สร้าง + key findings ให้ผู้ใช้

## References

| File | ใช้เมื่อ |
|------|---------|
| `references/industry-benchmarks.md` | Validate ตัวเลข, benchmark comparison |
| `references/financial-models.md` | สูตรคำนวณ Revenue, Cost, ROI, NPV, IRR |
| `references/simulation-models.md` | What-if scenarios |
| `references/document-structure.md` | Business plan section templates |

## Companion Skills — เรียกใช้เมื่อต้องการความเชี่ยวชาญเฉพาะด้าน

ในระหว่างทำ Business Plan ให้เรียก skills เหล่านี้เมื่อเข้า phase ที่เกี่ยวข้อง:

| Phase | Skill | เรียกเมื่อ | วิธีเรียก |
|-------|-------|----------|----------|
| **Simulation** | `financial-simulator` | ธุรกิจเป็น **โรงพยาบาล** — มี hospital-specific models (เตียง, ALOS, payer mix, drug cost) ที่ละเอียดกว่า generic models | `/financial-simulator` |
| **Market Analysis** | `market-competitors` | ต้องการ competitive intelligence เชิงลึก | ใช้ Agent เรียก |
| **Market Analysis** | `market-audit` | ต้องวิเคราะห์ marketing maturity ของธุรกิจที่มีอยู่แล้ว (expansion plan) | `/market-audit` |
| **Financial** | `flowaccount-tax` | ต้องคำนวณภาษีไทย (VAT, WHT, CIT, ภ.ง.ด.) ให้ถูกต้อง | `/flowaccount-tax` |
| **Financial** | `flowaccount-advanced` | ต้องวางโครงสร้างบัญชี, Chart of Accounts, หรือ tax planning | `/flowaccount-advanced` |
| **Pitch Deck** | `proposal-gen` | ต้อง tailor proposal สำหรับลูกค้า/นักลงทุนเฉพาะราย | `/proposal-gen` |
| **Document** | `board-report-generator` | ต้องสร้างรายงานสรุปแบบ Board Report | `/board-report` |
| **Hospital** | `ceo` / `hospital-ceo-agent` | ธุรกิจเป็นโรงพยาบาล ต้องการ strategic hospital management advice | `/ceo` |
| **Hospital** | `drug-cost-optimizer` | วิเคราะห์ต้นทุนยาเพื่อ optimize margin | `/drug-cost-optimizer` |

### วิธีตัดสินใจว่าจะเรียก Companion Skill:

1. **ถ้าธุรกิจเป็นโรงพยาบาล** → เรียก `financial-simulator` แทน generic simulation (มี models เฉพาะทาง)
2. **ถ้าต้องคำนวณภาษีไทย** → เรียก `flowaccount-tax` (มีความรู้ VAT, WHT, BOI ครบ)
3. **ถ้ามี website อยู่แล้ว** → เรียก `market-competitors` วิเคราะห์คู่แข่ง
4. **ถ้าต้อง pitch นักลงทุนเฉพาะราย** → เรียก `proposal-gen` ปรับ proposal ตามผู้รับ
5. **ถ้าไม่ตรงกับ companion skill ไหน** → ใช้ reference files ของ business-plan-suite เอง

### ข้อสำคัญ: อย่าทำซ้ำ
- ถ้าเรียก `financial-simulator` แล้ว ไม่ต้อง simulate ซ้ำเอง — ใช้ผลจาก skill นั้น
- ถ้าเรียก `flowaccount-tax` แล้ว ไม่ต้องคำนวณภาษีเอง — นำตัวเลขมาใส่ model

## Important Rules

1. **ห้ามใช้ memento skills** (memento-docx, memento-xlsx, memento-pptx) — เขียน python script ตรงๆ เสมอ
2. **ใช้ formulas ไม่ hardcode** — Financial model ต้อง formula-driven
3. **Validate กับ benchmarks เสมอ** — ก่อนส่งมอบต้อง flag ตัวเลขที่ผิดปกติ
4. **ภาษาอังกฤษสำหรับ documents** (default) แต่ถามผู้ใช้ก่อน
5. **Interactive** — ถามข้อมูลที่ขาด อย่าเดา
6. **Recalculate Excel ทุกครั้ง** ก่อนส่งมอบ
