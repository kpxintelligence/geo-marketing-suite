# Patterns — รูปแบบปัญหาและวิธีแก้ที่พิสูจน์แล้ว
# Biotech Lab — Proven Problem-Solution Patterns

---

## วิธีใช้ / How to Use

Agent อ่านไฟล์นี้ก่อนเริ่มวิเคราะห์ทุกครั้ง
ถ้าโจทย์ตรงกับ pattern ที่มี -> ใช้เป็น starting point -> ปรับตามบริบท

---

## Pattern Categories / หมวดหมู่

### Manufacturing Patterns / รูปแบบการผลิต

#### MFG-001: Batch Failure Rate สูง (Cell Therapy / Exosome)
```
Trigger: Batch failure rate > 10% หรือ 3 consecutive failed batches
Root causes (เรียงตามความถี่):
  1. Raw material variability (FBS lot, growth factor potency, media components)
  2. Environmental excursion (temperature, humidity, particle count)
  3. Operator error (aseptic technique, passage miscounting)
  4. Equipment malfunction (incubator, biosafety cabinet, centrifuge)
  5. Contamination (mycoplasma, endotoxin, adventitious agents)
Solution approach:
  -> QA Director: Ishikawa (fishbone) analysis ครอบคลุม 6M (Man, Machine, Material, Method, Measurement, Mother Nature)
  -> CSO: ทบทวน critical process parameters (CPPs) + critical quality attributes (CQAs)
  -> QA Director: raw material qualification review — ตรวจสอบ CoA, vendor audit
  -> COO: environmental monitoring trend analysis (EM data 3-6 เดือนย้อนหลัง)
  -> Action: CAPA initiation ตาม ICH Q10, root cause ต้อง verify ด้วย data ก่อน implement corrective action
Quick wins: tighten incoming QC for raw materials, increase EM frequency
Effectiveness: ★★★★☆
```

### Laboratory Patterns / รูปแบบห้องปฏิบัติการ

#### LAB-001: Genomic Test Turnaround Time (TAT) ช้าเกินกำหนด
```
Trigger: TAT > target SLA (เช่น WES > 21 days, pharmacogenomics panel > 10 days)
Root causes (เรียงตามความถี่):
  1. Sample backlog (ตัวอย่างเข้ามากกว่า capacity)
  2. Instrument downtime (sequencer maintenance, calibration)
  3. Bioinformatics pipeline bottleneck (compute resource, manual review)
  4. Re-run rate สูง (QC fail -> ต้อง re-extract / re-sequence)
  5. Report generation delay (clinical interpretation, sign-off backlog)
Solution approach:
  -> Lab Director: value stream mapping (VSM) จาก sample receipt ถึง report release
  -> CIO: bioinformatics pipeline optimization — batch scheduling, cloud burst capability
  -> QA Director: ตรวจสอบ re-run rate trend + root cause ของ QC failures
  -> COO: capacity planning — instrument utilization rate, shift scheduling
  -> Action: ระบุ bottleneck #1 จาก VSM แล้ว focus แก้จุดเดียวก่อน (Theory of Constraints)
Quick wins: pre-analytical checklist ลด re-runs, automated report templates
Effectiveness: ★★★★★
```

### People Patterns / รูปแบบบุคลากร

#### PPL-001: Key Scientist ลาออก / Retention Crisis
```
Trigger: Key scientist (PhD-level, > 3 years experience) ยื่นลาออก หรือ turnover > 15%
Root causes (เรียงตามความถี่ใน biotech):
  1. ค่าตอบแทนไม่แข่งขัน (vs pharma/MNC/overseas opportunities)
  2. ขาด career development + publication opportunity
  3. Burnout จาก GMP paperwork + routine production (ไม่ได้ทำ R&D)
  4. ถูก poach โดยคู่แข่ง / startup ที่ให้ equity
  5. วัฒนธรรมองค์กร — micromanagement, ไม่ได้มีส่วนร่วมในการตัดสินใจ
Solution approach:
  -> CHRO: exit interview analysis + compensation benchmark (Thailand biotech market)
  -> CSO: design "dual track" career path — production track + R&D/innovation track
  -> CEO: retention package สำหรับ key talent (equity/phantom stock, retention bonus, sabbatical)
  -> Knowledge management: knowledge transfer protocol ภายใน 2 สัปดาห์หลังแจ้งลาออก
     - Document critical SOPs ที่อยู่ใน "head knowledge" ของผู้ลาออก
     - Pair กับ successor อย่างน้อย 10 วันทำการ
     - Record training videos สำหรับ tacit knowledge
  -> Action: สร้าง succession plan สำหรับทุก key position (ไม่ใช่เฉพาะหลังเกิดเหตุ)
Quick wins: immediate counter-offer evaluation, knowledge capture sprint
Effectiveness: ★★★★☆
```

### Regulatory Patterns / รูปแบบกฎระเบียบ

#### REG-001: Thai FDA Registration ล่าช้า
```
Trigger: Registration timeline เกิน plan > 3 เดือน หรือได้รับ deficiency letter
Root causes (เรียงตามความถี่):
  1. เอกสาร technical file ไม่ครบ / ไม่ตรงตาม format ที่ อย. ต้องการ
  2. Potency assay ไม่ได้ validate ตามมาตรฐาน (อย. ขอ data เพิ่ม)
  3. GMP facility ยังไม่ผ่าน inspection (ต้อง fix findings ก่อน)
  4. Product classification ไม่ชัดเจน (ยา vs เครื่องมือแพทย์ vs cosmeceutical)
  5. ขาดผู้เชี่ยวชาญ regulatory affairs ที่มีประสบการณ์กับ อย.
Solution approach:
  -> RA Director: pre-submission meeting กับ อย. เพื่อ clarify requirements ก่อนยื่น
  -> QA Director: GMP readiness assessment — แก้ findings ทั้งหมดก่อน re-submit
  -> CSO: เตรียม potency assay validation package ตาม ICH Q2(R2) + FDA guidance
  -> CEO: พิจารณาจ้าง regulatory consultant ที่มี track record กับ อย.
  -> Action: สร้าง regulatory timeline + milestone tracker, review ทุก 2 สัปดาห์
Quick wins: pre-submission meeting, regulatory consultant engagement
Effectiveness: ★★★★☆
```

### Quality Patterns / รูปแบบคุณภาพ

#### QUA-001: Client Complaints — Exosome Product Quality
```
Trigger: Complaint rate > 2% หรือ major complaint จาก key client
Root causes (เรียงตามความถี่):
  1. Lot-to-lot variability (particle count, protein content, potency ไม่สม่ำเสมอ)
  2. Cold chain failure during shipping (ผลิตภัณฑ์เสียระหว่างขนส่ง)
  3. Stability issue (shelf life สั้นกว่าที่ label claim)
  4. Mismatch ระหว่าง client expectation กับ product specification
  5. Contamination detected post-release (endotoxin, sterility)
Solution approach:
  -> QA Director: complaint investigation ตาม CAPA process — classify severity (critical/major/minor)
  -> CSO: lot-to-lot consistency analysis — review CPPs + CQAs ของ batches ที่มีปัญหา
  -> COO: cold chain validation — temperature mapping ทั้ง shipping route
  -> QA Director: stability study review — accelerated + real-time data comparison
  -> BD Director: client communication — acknowledge ภายใน 24 ชม., investigation report ภายใน 30 วัน
  -> Action: ถ้า critical complaint -> product hold + potential recall assessment ทันที
Quick wins: enhanced release testing, temperature-monitoring devices in every shipment
Effectiveness: ★★★★★
```

---

## วิธีเพิ่ม Pattern ใหม่ / How to Add New Patterns

```
เมื่อ lesson learned เกิดซ้ำ >= 2 ครั้ง:
1. สร้าง pattern ใหม่ตามรูปแบบด้านบน
2. กำหนด Pattern ID (MFG-xxx, LAB-xxx, PPL-xxx, REG-xxx, QUA-xxx)
3. ระบุ trigger, root causes, solution approach
4. ให้คะแนน effectiveness (1-5 stars)
5. อัพเดทเมื่อมี data เพิ่ม
```

---

*Biotech Lab CEO Agent — Pre-loaded Patterns v1.0*
