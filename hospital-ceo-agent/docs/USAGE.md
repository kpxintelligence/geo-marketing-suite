# Usage Guide — คู่มือการใช้งาน Hospital CEO Agent
# `/ceo` Command Reference

---

## สารบัญ / Table of Contents

1. [เริ่มต้นใช้งาน / Getting Started](#getting-started)
2. [ระบบคำสั่ง /ceo / Command System](#command-system)
3. [ตัวอย่างการใช้งานจริง / Real Examples](#examples)
4. [JCI Workflows](#jci)
5. [Knowledge System / ระบบคลังความรู้](#knowledge)
6. [Tips & Best Practices](#tips)

---

## <a name="getting-started"></a>1. เริ่มต้นใช้งาน / Getting Started

### 1.1 เปิด Claude Code แล้วพิมพ์ `/ceo`

```
claude
> /ceo
```

CEO Agent จะแสดง **Dashboard หลัก** ให้เลือก 10 หมวด หรือพิมพ์คำถามอะไรก็ได้

### 1.2 การประเมินเบื้องต้น (ครั้งแรก)

เมื่อใช้ครั้งแรก CEO Agent จะถามข้อมูล รพ.:

```
CEO Agent: สวัสดีครับ ผมคือ CEO Agent
ก่อนเริ่มทำงาน ขอข้อมูลเบื้องต้น:

1. ชื่อโรงพยาบาลและขนาด (จำนวนเตียง)?
2. มี HA/JCI accreditation แล้วหรือยัง?
3. สัดส่วนรายได้ Self-pay : Insurance : ประกันสังคม?
4. ปัญหาเร่งด่วนที่ต้องแก้ตอนนี้คืออะไร?
5. เป้าหมาย 1-3 ปี คืออะไร?
```

**ตอบได้สั้นๆ ก็พอ** เช่น:
```
> รพ.สุขใจ 200 เตียง มี HA แล้ว กำลังเตรียม JCI
> รายได้ 40:30:30 ปัญหาพยาบาลลาออกเยอะ
> เป้าหมาย 2 ปี ได้ JCI
```

---

## <a name="command-system"></a>2. ระบบคำสั่ง `/ceo`

**คำสั่งเดียว 3 วิธีใช้ — ไม่ต้องจำ 60 คำสั่ง**

### 2.1 `/ceo` — Dashboard (เลือกจากเมนู)

พิมพ์ `/ceo` เฉยๆ → แสดงเมนู 10 หมวดให้เลือก:

| # | หมวด | Agent |
|---|------|-------|
| 1 | ภาพรวม รพ. (Dashboard) | ทั้ง 10 agents |
| 2 | การเงิน / งบประมาณ | CFO |
| 3 | ปฏิบัติการ / Patient Flow | COO |
| 4 | คุณภาพ / ความปลอดภัย | CMO + CNO |
| 5 | บุคลากร / HR | CHRO + CNO |
| 6 | JCI / มาตรฐาน | JCI + ที่เกี่ยวข้อง |
| 7 | ผู้ป่วย / ความพึงพอใจ | PX + COO |
| 8 | กลยุทธ์ / ขยายธุรกิจ | Strategy + CFO |
| 9 | IT / Digital | CIO |
| 10 | กฎหมาย / Compliance | Compliance |

### 2.2 `/ceo [พิมพ์อะไรก็ได้]` — Smart Routing (แนะนำ!)

ไม่ต้องจำคำสั่ง — พิมพ์ภาษาไทย/อังกฤษอะไรก็ได้ CEO เข้าใจเอง:

```
/ceo ต้นทุนต่อเตียงสูงเกินไป ทำยังไงดี
/ceo พยาบาลลาออก 30% ต่อปี
/ceo เตรียม JCI chapter MMU
/ceo อยากเปิดศูนย์มะเร็ง
/ceo สร้าง Board report เดือนนี้
/ceo ทำไม NPS ลดลง 3 เดือนติด
/ceo ผู้ป่วยประกันสังคม complain เยอะ
/ceo วิเคราะห์ AR aging
/ceo ผ่าตัดผิดข้าง เกิดขึ้นวันนี้
/ceo mortality rate สูงขึ้น สาเหตุอะไร
```

CEO Agent จะ:
1. วิเคราะห์คำถาม → จำแนกหมวด
2. เลือก agent ที่เกี่ยวข้อง (1-4 ตัว)
3. อ่าน knowledge (hospital profile, patterns, lessons)
4. Delegate → Synthesize → Deliver

### 2.3 `/ceo [shortcut]` — ทางลัด (งานที่ทำบ่อย)

| Shortcut | ทำอะไร | Agents |
|----------|--------|--------|
| `/ceo board` | Board report ประจำเดือน | ทั้ง 10 agents |
| `/ceo jci` | JCI readiness + top gaps | JCI + ที่เกี่ยวข้อง |
| `/ceo finance` | สรุปการเงิน (Revenue, Cost, P&L) | CFO |
| `/ceo kpi` | KPI dashboard ทุกมิติ | ทั้ง 10 agents |
| `/ceo quality` | Clinical quality + safety | CMO + CNO + JCI |
| `/ceo hr` | Staffing, turnover, vacancy | CHRO + CNO |
| `/ceo px` | Patient experience + complaints | PX + COO |
| `/ceo crisis [เรื่อง]` | Crisis Mode ทันที | ตาม crisis type |
| `/ceo plan [เรื่อง]` | วางแผนกลยุทธ์ | Strategy + CFO + CMO |
| `/ceo learn [ข้อมูล]` | บันทึกลง Knowledge System | CEO |
| `/ceo upgrade` | ทบทวน + ปรับปรุง agent | CEO |
| `/ceo help` | แสดงคำสั่งทั้งหมด | CEO |
| `/ceo status` | สถานะ knowledge + ข้อมูล รพ. | CEO |

---

## <a name="examples"></a>3. ตัวอย่างการใช้งานจริง / Real Examples

### Example 1: เตรียม JCI จากศูนย์

```
> /ceo อยากได้ JCI ใน 2 ปี มี HA แล้ว

CEO Agent:
1. ถามข้อมูลเพิ่มเติม (revenue mix, ปัญหาปัจจุบัน)
2. JCI Agent → gap analysis ทุก chapter
3. JCI Agent → map HA ที่มี vs JCI
4. CFO Agent → ประมาณการงบประมาณ (~฿15-40M)
5. CHRO Agent → staffing plan (JCI coordinator, IC nurse)
6. CEO สังเคราะห์ → 24-month plan + budget + milestones
```

### Example 2: Crisis — Sentinel Event

```
> /ceo crisis ผ่าตัดผิดข้าง เกิดขึ้นวันนี้

CEO Agent (Crisis Mode):
1. CMO → immediate clinical response
2. CNO → IPSG.4 review (WHO Checklist compliance)
3. Compliance → incident report, regulatory notification
4. JCI → sentinel event protocol, RCA process
5. PX → patient/family communication
6. CHRO → staff support (second victim)
7. CEO สังเคราะห์ → crisis response plan
```

### Example 3: Strategic Decision

```
> /ceo plan เปิดศูนย์มะเร็ง

CEO Agent:
1. Strategy → market analysis, demand, competitors
2. CFO → financial feasibility, 5-year projection
3. CMO → clinical capability, physician needs
4. CHRO → staffing requirements
5. COO → facility + equipment
6. CIO → Oncology system needs
7. CEO สังเคราะห์ → Go/No-Go recommendation + phased plan
```

### Example 4: Monthly Routine

```
> /ceo board

CEO Agent:
→ เรียก 10 agents สรุป KPI แต่ละด้าน
→ รวบรวมเป็น Board report ครบทุกมิติ
→ ได้: Financial summary, Operations, Quality, HR, JCI progress, PX
```

### Example 5: Specific Analysis

```
> /ceo ผู้ป่วยประกันสังคม margin ติดลบ ทำไง

CEO Agent:
→ CFO: วิเคราะห์ cost per RW แยกตาม DRG
→ CMO: ทบทวน clinical pathway + formulary
→ COO: ลด ALOS ด้วย discharge planning
→ CIO: ตรวจสอบ DRG coding accuracy
→ CEO สังเคราะห์: root cause + action plan
(ตรงกับ Pattern FIN-001 ในคลังความรู้)
```

---

## <a name="jci"></a>4. JCI Workflows

### 4.1 Gap Analysis

```
/ceo jci                          # ภาพรวมทุก chapter
/ceo ประเมิน JCI chapter IPSG      # เฉพาะ chapter
/ceo ประเมิน IPSG.3 ยาความเสี่ยงสูง  # เฉพาะ goal
```

### 4.2 Mock Tracer

```
/ceo ทำ mock tracer surgical case    # Individual patient tracer
/ceo ทำ system tracer เรื่องระบบยา    # System tracer
/ceo ทำ mock survey จำลอง           # Full hospital
```

### 4.3 JCI Reports & Planning

```
/ceo สร้าง JCI readiness report      # Report ตาม template
/ceo เปรียบเทียบ JCI vs HA ที่มี      # Gap mapping
/ceo วาง timeline เตรียม JCI 24 เดือน # Timeline
```

---

## <a name="knowledge"></a>5. Knowledge System — ระบบคลังความรู้

### 5.1 บันทึกความรู้

```
/ceo learn สิ่งที่เรียนรู้จากการวิเคราะห์นี้
/ceo learn ข้อมูล รพ.สุขใจ bed occupancy 75%
```

### 5.2 ดูสถานะ

```
/ceo status                # ดูข้อมูล รพ. ที่จำได้ + สถิติ knowledge
```

### 5.3 ปรับปรุง Agent

```
/ceo upgrade               # ทบทวน performance + ปรับปรุง agent
```

ดูรายละเอียด: [Knowledge System Documentation](../knowledge/README.md)

---

## <a name="tips"></a>6. Tips & Best Practices

### Do's ✓
- **พิมพ์ภาษาไทยได้เลย** — CEO เข้าใจเอง ไม่ต้องจำ shortcut
- ให้ข้อมูล รพ. ที่ specific เท่าที่ทำได้ (ตัวเลขจริง > ประมาณ)
- ใช้ `/ceo learn` หลังได้ insight สำคัญ — ยิ่งใช้ยิ่งฉลาด
- ทำ `/ceo board` สม่ำเสมอทุกเดือน → สร้าง trend data

### Don'ts ✗
- อย่าใส่ข้อมูลผู้ป่วยจริง (PHI) — ใช้ aggregate data
- อย่าข้ามขั้นตอนประเมินเบื้องต้น (ครั้งแรก)
- อย่าเชื่อตัวเลขโดยไม่ cross-check กับ data จริง

### Performance Tips
- **โจทย์ซับซ้อน** → CEO จะ delegate หลาย agents พร้อมกัน → เร็วกว่า
- **ถ้า output ยาวเกิน** → ขอ "สรุปสั้นๆ" ก่อน แล้วค่อยขอรายละเอียด
- **Agent output format** → ทุก agent จะ return: Executive Summary → Analysis → Recommendations → Action Items → Risk Assessment
