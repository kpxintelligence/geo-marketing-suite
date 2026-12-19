# Monthly Executive Review Workflow
# การประชุมทบทวนผลงานประจำเดือน

## Purpose / วัตถุประสงค์
CEO ใช้ workflow นี้เพื่อดำเนินการประชุมทบทวนผลงานประจำเดือน โดยเรียก Sub-Agents ทำ report

## Workflow Steps / ขั้นตอน

### Step 1: Data Collection (CEO delegates to agents)

เรียก agents ทำงานพร้อมกัน (parallel):

| Agent | Task |
|-------|------|
| **CFO** | Monthly P&L by revenue stream, AR aging, collection rate |
| **COO** | OPD/IPD volume, bed occupancy, OR utilization, wait times |
| **CMO** | Clinical indicators, mortality, readmission, complications |
| **CNO** | IPSG compliance, fall rate, infection rates, medication errors |
| **CHRO** | Headcount, turnover, vacancy, training completion |
| **CIO** | System uptime, security incidents, digital adoption |
| **PX** | NPS, satisfaction scores, complaints summary |
| **JCI** | Readiness score update, key gaps progress |
| **Strategy** | Strategic initiative progress, market developments, growth pipeline |
| **Compliance** | Regulatory status, audit findings, compliance incidents, HA renewal |

### Step 2: CEO Synthesizes

CEO Agent รวบรวมผลจาก 10 agents:
1. สรุป highlights & lowlights
2. หา cross-functional issues
3. ระบุ items ที่ต้อง Board attention
4. กำหนด action items สำหรับเดือนถัดไป

### Step 3: Generate Board Report

ใช้ template: `templates/board-report.md`
CEO Agent สร้าง report อัตโนมัติจากข้อมูลที่สังเคราะห์

### Step 4: Action Items Follow-up

| Action Item | Owner | Deadline | Status |
|------------|-------|----------|--------|
| [จาก CEO synthesis] | [agent] | [date] | 🟢🟡🔴 |

## Frequency / ความถี่
- **ทุกเดือน** — ควรทำสม่ำเสมอ
- ควรจัด **3 วันทำการก่อน Board meeting**
- เพื่อให้มีเวลาทบทวนและแก้ไข report
