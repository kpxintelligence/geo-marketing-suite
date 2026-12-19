# ISO Standards Overview — Biotech Laboratory
# ภาพรวมมาตรฐาน ISO สำหรับห้องปฏิบัติการไบโอเทค

---

## 1. ISO 15189:2022 — Medical Laboratories (4th Edition)

**ใช้สำหรับ:** ห้องปฏิบัติการทางการแพทย์ (genomic testing, clinical lab services)
**Accreditation body ในไทย:** สำนักมาตรฐานห้องปฏิบัติการ, กรมวิทยาศาสตร์การแพทย์ (DMSc)

### Key Requirements:
| Clause | Topic | สาระสำคัญ |
|:------:|-------|----------|
| 4 | General requirements | Impartiality, confidentiality |
| 5 | Structural requirements | Legal entity, management responsibility |
| 6 | Resource requirements | Personnel competency, facilities, equipment, IT systems |
| 7 | Process requirements | Pre-examination -> Examination -> Post-examination -> Reporting |
| 8 | Management system | Document control, risk management, internal audit, management review |

### Key Focus Areas for Genomic Lab:
- **Personnel competency** — documented training + competency assessment ทุก 12 เดือน
- **Method validation** — accuracy, precision, LOD, LOQ, reportable range ตาม ISO 20395 (qPCR/dPCR)
- **Equipment management** — calibration, maintenance, IQ/OQ per schedule
- **Pre-examination** — sample acceptance criteria, rejection criteria, transport conditions
- **Post-examination** — result review, clinical interpretation, turnaround time monitoring
- **EQA/PT participation** — External Quality Assessment ทุก program ที่มี

---

## 2. ISO/IEC 17025:2017 — Testing and Calibration Laboratories (3rd Edition)

**ใช้สำหรับ:** ห้องปฏิบัติการทดสอบ (research testing, non-clinical genomic testing)

### Key Requirements:
| Clause | Topic | สาระสำคัญ |
|:------:|-------|----------|
| 4 | General requirements | Impartiality, confidentiality |
| 5 | Structural requirements | Legal responsibility |
| 6 | Resource requirements | Personnel, facilities, equipment, metrological traceability |
| 7 | Process requirements | Method selection/validation, sampling, handling, measurement uncertainty |
| 8 | Management system | Option A (full QMS) or Option B (ISO 9001-aligned) |

### Key Differences from ISO 15189:
| Aspect | ISO 15189 | ISO 17025 |
|--------|-----------|-----------|
| Scope | Medical laboratories | Testing/calibration labs |
| Patient focus | Yes — clinical context required | No — test results only |
| Clinical interpretation | Required | Not required |
| Measurement uncertainty | Required | Required (more rigorous) |
| Thai accreditation | DMSc (LA program) | NSC/TISI or DMSc |

---

## 3. ISO 20387:2018 — Biobanking

**ใช้สำหรับ:** Stem cell banking, tissue storage, sample repositories

### Key Requirements:
- **Collection** — informed consent, donor eligibility, sample identification
- **Processing** — validated methods for processing biological material
- **Storage** — temperature monitoring, alarm systems, backup storage
- **Distribution** — chain of custody, transport validation, material transfer agreements
- **Data management** — LIMS, traceability, data integrity
- **Quality management** — risk-based approach, CAPA, management review

### Companion Standard:
- **ISO 21899:2020** — Validation/verification of processing methods for biological material in biobanks (stability studies, process validation)

---

## 4. ISO 14644 — Cleanrooms and Controlled Environments

### ISO 14644-1:2015 — Classification Table

| ISO Class | >= 0.1 um | >= 0.2 um | >= 0.3 um | >= 0.5 um | >= 1.0 um | >= 5.0 um |
|:---------:|:---------:|:---------:|:---------:|:---------:|:---------:|:---------:|
| ISO 1 | 10 | 2 | — | — | — | — |
| ISO 2 | 100 | 24 | 10 | 4 | — | — |
| ISO 3 | 1,000 | 237 | 102 | 35 | 8 | — |
| ISO 4 | 10,000 | 2,370 | 1,020 | 352 | 83 | — |
| **ISO 5** | 100,000 | 23,700 | 10,200 | **3,520** | 832 | 29 |
| ISO 6 | 1,000,000 | 237,000 | 102,000 | 35,200 | 8,320 | 293 |
| **ISO 7** | — | — | — | **352,000** | 83,200 | 2,930 |
| **ISO 8** | — | — | — | **3,520,000** | 832,000 | 29,300 |

*Units: maximum permitted particles per cubic meter*

### ISO 14644-2:2015 — Monitoring Requirements:
- Monitoring plan based on risk assessment
- **ISO 5**: continuous particle monitoring during operations
- **ISO 7-8**: periodic monitoring (frequency per risk assessment)
- Re-classification testing at defined intervals
- Trend analysis and review

### Mapping to EU GMP Grades:

| EU GMP Grade | At Rest | In Operation |
|:------------:|:-------:|:------------:|
| A | ISO 5 | ISO 5 |
| B | ISO 5 | ISO 7 |
| C | ISO 7 | ISO 8 |
| D | ISO 8 | Not defined |

---

## References / เอกสารอ้างอิง

- ISO 15189:2022, ISO/IEC 17025:2017, ISO 20387:2018, ISO 21899:2020
- ISO 14644-1:2015, ISO 14644-2:2015
- ISO 20395:2019 (qPCR/dPCR performance evaluation)
- DMSc Laboratory Accreditation scheme documentation
- Core Textbooks & Standards reference library (Refs #94-102)

---

*Biotech Lab CEO Agent — ISO Standards Overview v1.0*
