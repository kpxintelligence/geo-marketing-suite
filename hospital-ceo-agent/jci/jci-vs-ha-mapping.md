# JCI ↔ HA Thailand Mapping
# ตารางเปรียบเทียบ JCI กับ HA ประเทศไทย

## Purpose / วัตถุประสงค์

สำหรับ รพ.ที่มี HA แล้ว ใช้ mapping นี้เพื่อ:
1. ดูว่า HA cover JCI ข้อไหนบ้าง (ไม่ต้องเริ่มจากศูนย์)
2. ระบุ gap ที่ JCI ต้องการเพิ่มเติมจาก HA
3. วางแผน dual accreditation อย่างมีประสิทธิภาพ

## Mapping Matrix / ตารางเปรียบเทียบ

### IPSG — International Patient Safety Goals

| JCI Standard | HA ที่สอดคล้อง | Coverage | Gap / ต้องทำเพิ่ม |
|-------------|---------------|----------|-----------------|
| IPSG.1 Patient ID | II-1 ระบบดูแลผู้ป่วย | Partial | ต้อง formalize 2-identifier policy, wristband system |
| IPSG.2 Communication | II-1 + II-3 | Partial | SBAR template, critical value list, read-back policy |
| IPSG.3 High-Alert Meds | II-4 ระบบยา | Partial | HAM list, LASA list, concentrated electrolyte policy |
| IPSG.4 Safe Surgery | II-1 | Partial | WHO Checklist (3 phases), site marking policy |
| IPSG.5 Infection | II-2 ระบบ IC | Good | เพิ่ม bundle approach (CLABSI, CAUTI, VAP), antibiotic stewardship |
| IPSG.6 Falls | II-1 | Partial | Standardized fall assessment tool, tiered interventions |

### Patient-Centered Chapters

| JCI Chapter | HA Part ที่สอดคล้อง | Coverage | Key Gaps |
|------------|-------------------|----------|----------|
| **ACC** Access to Care | III-1 การเข้าถึง, III-6 ต่อเนื่อง | Good | Admission criteria formalization, transfer policy detail |
| **PFR** Patient Rights | III-5 ให้ข้อมูล | Moderate | Informed consent process, advance directive, abuse protocol |
| **AOP** Assessment | III-2 การประเมิน | Good | Lab/Rad quality program, reassessment frequency policy |
| **COP** Care of Patients | III-3,4 วางแผน/รักษา | Good | High-risk patient policies (detailed), pain management program |
| **ASC** Anesthesia/Surgery | III-4 | Moderate | Pre-anesthesia assessment form, PACU criteria, WHO checklist |
| **MMU** Medication | II-4 ระบบยา | Good | Medication reconciliation, 5 Rights audit, BCMA |
| **PFE** Patient Education | III-5 ให้ข้อมูล | Moderate | Teach-back method, education assessment, documentation |

### Organization Management Chapters

| JCI Chapter | HA Part ที่สอดคล้อง | Coverage | Key Gaps |
|------------|-------------------|----------|----------|
| **QPS** Quality | I-4 วัด/วิเคราะห์ + Part IV | Good | Sentinel event definition (JCI-specific), RCA format, FMEA |
| **PCI** Infection | II-2 ระบบ IC | Good | ICRA for construction, bundles compliance data, antibiogram |
| **GLD** Governance | I-1,2 การนำ/กลยุทธ์ | Moderate | Code of ethics, culture of safety survey, leadership walk-rounds |
| **FMS** Facility | II-8,9 สิ่งแวดล้อม/อุปกรณ์ | Moderate | **6 Written Plans**, drill documentation, utility testing logs |
| **SQE** Staff | I-5 บุคลากร | Moderate | Primary source verification, OPPE/FPPE, credentialing format |
| **MOI** Information | II-3 เวชระเบียน | Moderate | "Do Not Use" abbreviation list, data security/PDPA alignment |

## Effort Estimation / ประมาณการความพยายาม

### สำหรับ รพ.ที่มี HA อยู่แล้ว:

| JCI Chapter | Effort Level | Timeline | Main Work |
|------------|-------------|----------|-----------|
| IPSG | Medium | 3-6 เดือน | Formalize policies, train staff, audit compliance |
| ACC | Low | 2-3 เดือน | Document existing practices, add criteria |
| PFR | Medium | 3-6 เดือน | Consent forms, advance directive, abuse protocol |
| AOP | Low-Medium | 2-4 เดือน | Lab/Rad quality program, assessment forms |
| COP | Low-Medium | 2-4 เดือน | High-risk policies, pain program |
| ASC | Medium | 3-6 เดือน | WHO Checklist, PACU criteria, documentation |
| MMU | Medium | 4-6 เดือน | Medication reconciliation, HAM/LASA, audits |
| PFE | Low | 2-3 เดือน | Education forms, teach-back training |
| QPS | Medium | 4-6 เดือน | Sentinel event/RCA framework, FMEA |
| PCI | Low | 2-3 เดือน | Bundle approach, ICRA documentation |
| GLD | Medium-High | 4-8 เดือน | Ethics framework, safety culture, walk-rounds |
| FMS | High | 6-12 เดือน | **6 Written Plans**, drill program, testing logs |
| SQE | High | 6-12 เดือน | Credentialing system, OPPE/FPPE, verification |
| MOI | Medium | 4-6 เดือน | Record standards, abbreviations, security |

### Priority Sequence (แนะนำ):
1. **IPSG** — ทำก่อนเสมอ (surveyor ดูก่อน)
2. **FMS** — ใช้เวลานานที่สุด เริ่มเร็ว
3. **SQE** — credentialing ใช้เวลาเก็บเอกสาร
4. **GLD** — leadership commitment ต้องมาก่อน
5. ที่เหลือ — ทำ parallel ได้

## Dual Accreditation Strategy / กลยุทธ์รับรองคู่

### Benefits of Both HA + JCI:
- HA = foundation ระดับชาติ (mandatory for insurance contracts)
- JCI = international recognition (medical tourism, premium positioning)

### Approach:
1. ใช้ HA framework เป็น base → ลด effort ~30-40%
2. เพิ่ม JCI-specific requirements on top
3. Maintain single quality system ที่ cover ทั้งสอง
4. One document set ที่ map ได้ทั้ง HA และ JCI
