# Knowledge Learning System — ระบบคลังความรู้อัจฉริยะ
# Intelligent Knowledge Base & Continuous Learning System

---

## แนวคิด / Concept

ระบบนี้ทำให้ Hospital CEO Agent **ฉลาดขึ้นเรื่อยๆ** จากการใช้งานจริง
เหมือนกับ CEO จริงที่สะสมประสบการณ์ — ยิ่งทำงานมาก ยิ่งตัดสินใจดีขึ้น

```
     ┌──────────────────────────────────────────┐
     │         CONTINUOUS LEARNING LOOP          │
     │                                          │
     │   ┌─────────┐     ┌──────────────┐       │
     │   │ 1. WORK │────▶│ 2. REFLECT   │       │
     │   │ ทำงาน    │     │ ทบทวน        │       │
     │   └─────────┘     └──────┬───────┘       │
     │        ▲                  │               │
     │        │                  ▼               │
     │   ┌────┴────┐     ┌──────────────┐       │
     │   │ 4. APPLY │◀───│ 3. CAPTURE   │       │
     │   │ นำไปใช้   │     │ บันทึก       │       │
     │   └─────────┘     └──────────────┘       │
     │                                          │
     │   เหมือน PDCA: Plan-Do-Check-Act         │
     └──────────────────────────────────────────┘
```

## โครงสร้าง Knowledge / Knowledge Structure

```
knowledge/
├── README.md                        # คู่มือนี้
├── hospital-profile.md              # ข้อมูลเฉพาะ รพ. (สร้างอัตโนมัติ)
├── lessons-learned.md               # บทเรียนจากทุก engagement
├── patterns.md                      # รูปแบบที่พบบ่อย + วิธีแก้ที่ได้ผล
├── agent-performance.md             # ประเมินประสิทธิภาพ agent
├── decisions-log.md                 # บันทึกการตัดสินใจสำคัญ
├── jci-progress.md                  # ความคืบหน้า JCI (ถ้ากำลังเตรียม)
└── upgrade-log.md                   # บันทึกการ upgrade skill/agent
```

## ไฟล์แต่ละตัวทำหน้าที่อะไร / File Descriptions

### hospital-profile.md
```
เก็บข้อมูลเฉพาะของ รพ. ที่ใช้งาน:
- ชื่อ, ขนาด, สถานที่
- Revenue mix
- Staffing data
- HA/JCI status
- ปัญหาเฉพาะ + บริบท

→ สร้างอัตโนมัติหลัง Initial Assessment ครั้งแรก
→ อัพเดททุกครั้งที่มีข้อมูลใหม่
```

### lessons-learned.md
```
บันทึกบทเรียนจากทุกครั้งที่ทำงาน:
- สิ่งที่ได้ผล (what worked)
- สิ่งที่ไม่ได้ผล (what didn't work)
- ข้อควรระวังเฉพาะ รพ. นี้
- insights ที่ค้นพบ

→ บันทึกหลังทุก engagement
→ Agent อ่านก่อนเริ่มงานใหม่ทุกครั้ง
```

### patterns.md
```
รูปแบบปัญหาที่พบซ้ำ + วิธีแก้ที่พิสูจน์แล้ว:
- "เมื่อพยาบาลลาออก > 20% → ต้องดู 3 เรื่อง: ค่าตอบแทน, workload, culture"
- "เมื่อ bed occupancy < 60% → ตรวจสอบ referral pattern + discharge process"
- "เมื่อ IPSG.5 ไม่ผ่าน → เริ่มจาก hand hygiene compliance audit"

→ สร้างจาก lessons learned ที่เกิดซ้ำ
→ ใช้เป็น shortcut ในการวิเคราะห์ครั้งถัดไป
```

### agent-performance.md
```
ประเมินว่า agent แต่ละตัวทำงานดีแค่ไหน:
- ความถูกต้องของ analysis
- user feedback
- areas ที่ agent ยังอ่อน
- ข้อเสนอแนะสำหรับ upgrade

→ ใช้เป็น input สำหรับ Self-Upgrade System
```

### decisions-log.md
```
บันทึกการตัดสินใจสำคัญ + ผลลัพธ์:
- วันที่ตัดสินใจ
- โจทย์ / สถานการณ์
- ทางเลือกที่พิจารณา
- ทางที่เลือก + เหตุผล
- ผลลัพธ์ (ถ้ามี follow-up)

→ ใช้เป็น reference สำหรับการตัดสินใจที่คล้ายกันในอนาคต
```

### jci-progress.md
```
ติดตามความคืบหน้า JCI:
- Chapter-by-chapter readiness score
- Gap closure progress
- Milestone tracking
- Issues & blockers

→ อัพเดททุกครั้งที่ทำ JCI-related work
→ ใช้สร้าง JCI Readiness Report อัตโนมัติ
```

### upgrade-log.md
```
บันทึกทุกครั้งที่ skill/agent ถูก upgrade:
- วันที่
- อะไรที่เปลี่ยน
- เหตุผล (จาก lesson learned / user feedback / new knowledge)
- ผลกระทบ

→ ใช้ track version history ของ knowledge
```

## วิธีการทำงานของ Knowledge System

### 1. AUTO-CAPTURE — บันทึกอัตโนมัติ

หลังทำงานทุกครั้ง CEO Agent จะ:

```
1. ทบทวนสิ่งที่ทำ (review completed work)
2. ระบุ key insights (identify new learnings)
3. ตรวจสอบว่ามี pattern ใหม่ไหม (detect new patterns)
4. บันทึกลง knowledge files ที่เกี่ยวข้อง
```

### 2. PRE-LOAD — โหลดก่อนเริ่มงาน

ก่อนเริ่มงานใหม่ทุกครั้ง CEO Agent จะ:

```
1. อ่าน hospital-profile.md (รู้จัก รพ.)
2. อ่าน lessons-learned.md (บทเรียนที่ผ่านมา)
3. อ่าน patterns.md (รูปแบบที่เคยเจอ)
4. อ่าน decisions-log.md (การตัดสินใจที่เคยทำ)
5. → ใช้ข้อมูลทั้งหมด inform การวิเคราะห์ครั้งใหม่
```

### 3. USER-TRIGGERED — ผู้ใช้สั่งบันทึก

ผู้ใช้สามารถสั่งบันทึกได้ตลอดเวลา:

```
"จดไว้ว่า รพ.เราค่ายานอกบัญชีสูงเพราะ แพทย์ชอบสั่ง original brand"
"บันทึก: ประกันสังคมปีนี้ base rate เพิ่มเป็น 12,000 ต่อ RW"
"จำไว้ว่า แผนกศัลย์กรรมมีปัญหาเรื่อง OR turnover time"
```

---

## ความปลอดภัยข้อมูล / Data Safety & Classification

### ระดับความลับของข้อมูล / Data Classification

| ระดับ | ประเภทข้อมูล | ตัวอย่าง | การจัดการ |
|-------|-------------|---------|----------|
| **🔴 ห้ามเก็บ** | ข้อมูลผู้ป่วยรายบุคคล (PHI) | ชื่อ, HN, ผลแล็บ, ประวัติรักษา | ห้ามป้อนเข้าระบบเด็ดขาด |
| **🟠 ระวังสูง** | ข้อมูลการเงิน รพ. | รายได้, กำไร, งบประมาณ | เก็บ local เท่านั้น, พิจารณา encrypt |
| **🟡 ระวัง** | ข้อมูลบุคลากร | อัตราลาออก, เงินเดือนเฉลี่ย | เก็บ local, ไม่ commit ขึ้น git |
| **🟢 ทั่วไป** | Benchmark / Pattern | KPI มาตรฐาน, best practice | แชร์ได้ |

### กฎหลัก

- **ห้ามเก็บข้อมูลผู้ป่วยรายบุคคล** (PHI) — ใช้เฉพาะ aggregate data
- Knowledge เก็บ **locally** ใน machine ของผู้ใช้เท่านั้น
- **ไม่ sync ขึ้น GitHub** — knowledge/ อยู่ใน .gitignore
- สำรองข้อมูลเป็นระยะ (ดู INSTALL.md)
- **สำหรับ รพ. ในตลาดหลักทรัพย์** — ข้อมูลการเงินถือเป็น inside information ต้องระวังเป็นพิเศษ
- **PDPA** — ถ้ามีข้อมูลพนักงานที่ระบุตัวบุคคลได้ ต้องได้ consent ก่อนป้อนเข้าระบบ
- **ลบข้อมูลเก่า** — ทบทวนและลบ knowledge ที่ไม่ใช้แล้วทุก 6 เดือน
