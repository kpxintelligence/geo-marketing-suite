# Crisis Management Workflow
# การจัดการสถานการณ์วิกฤต

## Purpose / วัตถุประสงค์
CEO Agent ใช้ workflow นี้เมื่อเกิดสถานการณ์วิกฤตในโรงพยาบาล

## Crisis Types / ประเภทวิกฤต

### Level 1 — Critical (ดำเนินการทันที)
- Sentinel event (ผู้ป่วยเสียชีวิตโดยไม่คาดคิด, ผ่าตัดผิดข้าง)
- Mass casualty incident
- Infrastructure failure (ไฟดับทั้ง รพ., น้ำท่วม)
- Cyberattack / Data breach
- Fire / Explosion
- สื่อมวลชนเข้าถึง (media crisis)

### Level 2 — Major (ดำเนินการภายใน 24 ชม.)
- Disease outbreak in hospital
- Key equipment failure (CT, OR)
- Senior physician misconduct
- Regulatory violation discovered
- Major patient complaint (potential legal)

### Level 3 — Moderate (ดำเนินการภายใน 72 ชม.)
- Staff walkout / mass resignation
- Supply chain disruption
- System downtime >4 hours
- Recurring quality issue identified

## Crisis Response Framework / กรอบรับมือวิกฤต

### Step 1: ASSESS (ประเมิน) — ทำทันที

CEO Agent ประเมิน:
```
1. What happened? (เกิดอะไร)
2. Who is affected? (กระทบใคร — ผู้ป่วย? เจ้าหน้าที่? ชุมชน?)
3. What is the severity? (ความรุนแรง — Level 1/2/3)
4. Is it ongoing or contained? (ยังเกิดอยู่หรือควบคุมได้แล้ว)
```

### Step 2: ACTIVATE (เรียกทีม)

| Crisis Type | Lead Agent | Supporting Agents |
|------------|------------|-------------------|
| Clinical incident | CMO | CNO, JCI, Compliance |
| Operations failure | COO | CIO, CFO |
| HR crisis | CHRO | CEO, Compliance |
| Cyber/data breach | CIO | Compliance, CFO |
| Media/reputation | Strategy | CEO, PX |
| Regulatory issue | Compliance | CMO, CEO |
| Financial crisis | CFO | CEO, Strategy |

### Step 3: CONTAIN (ควบคุม)

1. **Immediate safety** — ปกป้องผู้ป่วยและเจ้าหน้าที่
2. **Stop the bleeding** — หยุดสิ่งที่กำลังก่อให้เกิดปัญหา
3. **Preserve evidence** — เก็บหลักฐาน (สำหรับ RCA, legal)
4. **Communication** — แจ้งคนที่ต้องรู้ (internal first)

### Step 4: COMMUNICATE (สื่อสาร)

| Audience | When | Who | Channel |
|----------|------|-----|---------|
| Immediate team | ทันที | Lead Agent | Direct |
| Hospital leadership | ภายใน 1 ชม. | CEO | Emergency meeting |
| Staff | ภายใน 4 ชม. | CHRO | Internal memo |
| Patient/Family | ภายใน 4 ชม. | CMO + PX | In person |
| Board | ภายใน 24 ชม. | CEO | Call/meeting |
| Media | ถ้าจำเป็น | CEO + Strategy | Official statement |
| Regulators | ตามกฎหมาย | Compliance | Official report |

### Step 5: INVESTIGATE (สืบสวน)

- **RCA (Root Cause Analysis)** — ภายใน 45 วัน
- **Timeline reconstruction** — เรียงเหตุการณ์ตามเวลา
- **Contributing factors** — ปัจจัยที่เกี่ยวข้อง
- **System issues** — ปัญหาเชิงระบบ (ไม่ใช่แค่คน)

### Step 6: RESOLVE & IMPROVE (แก้ไขและปรับปรุง)

1. Corrective actions (แก้ปัญหาเฉพาะหน้า)
2. Preventive actions (ป้องกันไม่ให้เกิดอีก)
3. System-level changes
4. Policy/SOP revision
5. Training/retraining
6. Follow-up monitoring

### Step 7: REPORT (รายงาน)

- Internal incident report
- Board notification
- Regulatory report (ถ้าจำเป็น)
- Lessons learned document
- QPS data update (JCI)
