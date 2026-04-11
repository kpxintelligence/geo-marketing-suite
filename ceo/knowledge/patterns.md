# Patterns — รูปแบบปัญหาและวิธีแก้ที่พิสูจน์แล้ว
# Proven Problem-Solution Patterns

---

## วิธีใช้ / How to Use

Agent อ่านไฟล์นี้ก่อนเริ่มวิเคราะห์ทุกครั้ง
ถ้าโจทย์ตรงกับ pattern ที่มี → ใช้เป็น starting point → ปรับตามบริบท

---

## Pattern Categories / หมวดหมู่

### Financial Patterns / รูปแบบการเงิน

#### FIN-001: Social Security Margin ติดลบ
```
Trigger: SSO revenue < SSO cost
Root causes (เรียงตามความถี่):
  1. High drug cost (ใช้ยา original แทน generic)
  2. Long ALOS (นอน รพ. นานกว่า DRG benchmark)
  3. Inappropriate admission (admit cases ที่ควรเป็น OPD)
  4. Coding error (DRG code ไม่ตรง → ได้ RW ต่ำกว่าที่ควร)
Solution approach:
  → CFO: วิเคราะห์ cost per RW แยกตาม DRG
  → CMO: ทบทวน clinical pathway + formulary
  → COO: ลด ALOS ด้วย discharge planning
  → CIO: ตรวจสอบ DRG coding accuracy
Effectiveness: ★★★★☆
```

#### FIN-002: AR Days สูงเกินไป (>60 วัน)
```
Trigger: AR aging > 60 days
Root causes:
  1. Insurance claim rejection (เอกสารไม่ครบ)
  2. Late billing (ส่ง claim ช้า)
  3. SSO e-Claim errors
  4. Patient bad debt (self-pay ไม่จ่าย)
Solution approach:
  → CFO: AR aging analysis แยก payer
  → CIO: ตรวจสอบ billing system
  → COO: streamline claim process
Effectiveness: ★★★★☆
```

### Operations Patterns / รูปแบบปฏิบัติการ

#### OPS-001: OPD Wait Time สูง
```
Trigger: Average wait time > 45 min
Root causes:
  1. Bottleneck ที่ registration (กรอกเอกสาร/ตรวจสิทธิ)
  2. แพทย์มาสาย / clinic เริ่มช้า
  3. Lab/X-ray turnaround ช้า
  4. ไม่มีระบบ appointment / walk-in เยอะเกิน
Solution approach:
  → COO: process mapping หา bottleneck
  → CIO: ระบบ queue management + appointment
  → CMO: physician schedule optimization
  → PX: wait time communication to patients
Effectiveness: ★★★★★
```

#### OPS-002: Bed Occupancy ต่ำ (<60%)
```
Trigger: Occupancy consistently < 60%
Root causes:
  1. ผู้ป่วยน้อย (demand issue)
  2. ALOS สั้นเกินไป (discharge เร็วเกิน)
  3. Referral pattern เปลี่ยน (คู่แข่งรับไปแทน)
  4. Seasonal variation
Solution approach:
  → Strategy: market analysis + referral development
  → COO: bed type optimization (ลด ward เพิ่ม private)
  → CMO: review admission criteria
  → PX: patient retention strategy
Effectiveness: ★★★☆☆ (ขึ้นกับ root cause)
```

### People Patterns / รูปแบบบุคลากร

#### PPL-001: Nurse Turnover สูง (>20%)
```
Trigger: Annual nurse turnover > 20%
Root causes (เรียงตามความถี่ในไทย):
  1. ค่าตอบแทนไม่แข่งขัน (โดยเฉพาะ vs รพ.เอกชนใหญ่)
  2. Workload สูง (staffing ratio ไม่พอ)
  3. ขาด career development
  4. วัฒนธรรมองค์กร / ความสัมพันธ์กับหัวหน้า
  5. ไปทำงานต่างประเทศ (Middle East, Singapore)
Solution approach:
  → CHRO: exit interview analysis + compensation benchmark
  → CNO: workload assessment + staffing ratio review
  → CFO: budget impact analysis + ROI ของ retention program
  → PX: ผลกระทบ turnover ต่อ patient experience
Quick wins: retention bonus, flexible scheduling, recognition program
Effectiveness: ★★★★☆
```

### Quality Patterns / รูปแบบคุณภาพ

#### QUA-001: IPSG Implementation ไม่สำเร็จ
```
Trigger: IPSG compliance < 80% หลัง implement 6 เดือน
Root causes:
  1. ทำเฉพาะนโยบาย ไม่ได้ลงมือปฏิบัติ (policy vs practice)
  2. Staff ไม่เข้าใจเหตุผล (training = lecture, ไม่ใช่ practice)
  3. ไม่มี audit/monitoring → ไม่รู้ว่าทำหรือไม่ทำ
  4. Leadership ไม่ให้ความสำคัญ (ทำเพราะต้องทำ ไม่ใช่เพราะอยากทำ)
Solution approach:
  → CNO: bedside training + daily audit (ไม่ใช่ lecture)
  → CMO: physician champion สำหรับแต่ละ IPSG
  → CEO: leadership walk-round เน้น IPSG
  → JCI: compliance monitoring dashboard
Effectiveness: ★★★★★
```

### Patient Experience Patterns / รูปแบบประสบการณ์ผู้ป่วย

#### PX-001: SSO Patients รู้สึกถูก Discriminate
```
Trigger: SSO satisfaction << Self-pay satisfaction (gap >15%)
Root causes:
  1. แยก flow ชัดเจน (ประกันสังคมไปทางนี้ เงินสดไปทางนั้น)
  2. Staff ทัศนคติต่างกัน (service ดีกว่าเมื่อเป็น self-pay)
  3. Wait time ยาวกว่า (เพราะ volume สูง)
  4. ห้อง/สิ่งอำนวยความสะดวกต่างกัน
Solution approach:
  → PX: mystery patient audit แยก payer type
  → CHRO: service training เน้น equal treatment
  → COO: แยก flow ด้วย efficiency ไม่ใช่ payer type
  → CEO: policy "same standard of care, different amenities"
Effectiveness: ★★★★☆
```

---

## วิธีเพิ่ม Pattern ใหม่ / How to Add New Patterns

```
เมื่อ lesson learned เกิดซ้ำ ≥ 2 ครั้ง:
1. สร้าง pattern ใหม่ตามรูปแบบด้านบน
2. กำหนด Pattern ID (FIN-xxx, OPS-xxx, PPL-xxx, QUA-xxx, PX-xxx)
3. ระบุ trigger, root causes, solution approach
4. ให้คะแนน effectiveness (★1-5)
5. อัพเดทเมื่อมี data เพิ่ม
```
