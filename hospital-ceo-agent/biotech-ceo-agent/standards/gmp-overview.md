# GMP Standards Overview — Cell Therapy & Genomic Laboratory
# ภาพรวมมาตรฐาน GMP สำหรับ Cell Therapy และ Genomic Lab

---

## 1. EU GMP Annex 1 (Revised 2022) — Manufacture of Sterile Products

**สาระสำคัญสำหรับ cell therapy facility:**

- **Contamination Control Strategy (CCS)** — เอกสารหลักที่ต้องมี; ครอบคลุมทุก risk ของ contamination
- **Cleanroom classification** — Grade A (ISO 5), B (ISO 5 at rest / ISO 7 in operation), C (ISO 7/8), D (ISO 8)
- **Personnel gowning** — gowning qualification program, Grade A/B ต้อง full gowning + goggles
- **Environmental monitoring (EM)** — viable + non-viable particle monitoring; alert & action limits per grade
- **Process simulation (media fills)** — ต้องทำอย่างน้อย 2 ครั้ง/ปี/line; ≥ 5,000 units ต่อ campaign ถ้า batch size ใหญ่
- **Aseptic technique** — closed systems preferred; open processing ใน Grade A + Grade B background
- **Data integrity** — electronic records ต้องมี audit trail

### Key change from 2022 revision:
- เน้น CCS approach แทน prescriptive limits
- Strengthened requirements for barrier technology (RABS/isolators)
- Enhanced EM requirements

---

## 2. FDA 21 CFR 1271 — Human Cells, Tissues, and Cellular/Tissue-Based Products (HCT/Ps)

**สาระสำคัญ:**

- **Subpart A** — Scope: HCT/Ps regulated under Section 361 (minimal manipulation + homologous use) vs Section 351 (BLA required)
- **Subpart B** — Registration: ต้องลงทะเบียนสถานประกอบการกับ FDA
- **Subpart C** — Donor eligibility: screening + testing for communicable diseases (HIV, HBV, HCV, syphilis, etc.)
- **Subpart D** — Current Good Tissue Practice (cGTP):
  - Facility controls
  - Environmental controls
  - Equipment validation
  - Supplies and reagents QC
  - Recovery, processing, storage, labeling, distribution
  - Tracking: donor-to-recipient traceability
  - Complaint handling + adverse event reporting

### 351 vs 361 Classification:
| Criteria | Section 361 (cGTP only) | Section 351 (BLA required) |
|----------|------------------------|---------------------------|
| Manipulation | Minimal | More-than-minimal |
| Use | Homologous | Non-homologous |
| Combination | No drug/device combo | May combine |
| Systemic effect | No (or autologous) | Yes |

**MSC products ส่วนใหญ่** → Section 351 → ต้องทำ IND/BLA pathway

---

## 3. PIC/S GMP Guide (PE 009) — Thai FDA Alignment

- **ไทยเป็นสมาชิก PIC/S ตั้งแต่ 2016** — Thai FDA GMP aligned กับ PIC/S
- **PIC/S PE 009-16** ครอบคลุม:
  - Quality management system (Chapter 1)
  - Personnel (Chapter 2) — training, hygiene, gowning
  - Premises and equipment (Chapters 3-4)
  - Documentation (Chapter 4) — SOPs, batch records, specifications
  - Production (Chapter 5) — validation, process controls
  - Quality control (Chapter 6) — lab testing, stability studies
  - Contract manufacture and analysis (Chapter 7)
  - Complaints and product recall (Chapter 8)
  - Self-inspection (Chapter 9)

### Annex relevance for biotech lab:
| Annex | Content | Relevance |
|:-----:|---------|:---------:|
| 1 | Sterile products | Cell therapy manufacturing |
| 2 | Biological products | Stem cell / exosome products |
| 11 | Computerized systems | LIMS, MES, electronic batch records |
| 15 | Qualification and validation | Equipment IQ/OQ/PQ |

---

## 4. Cleanroom Classification — ISO 14644

### ISO 14644-1: Classification by Particle Concentration

| ISO Class | Particles >= 0.5 um/m3 | EU GMP Grade | Typical Use |
|:---------:|:----------------------:|:------------:|-------------|
| ISO 5 | 3,520 | Grade A (operation) / Grade B (at rest) | Open processing, aseptic filling |
| ISO 7 | 352,000 | Grade B (operation) / Grade C (at rest) | Background for Grade A, gowning |
| ISO 8 | 3,520,000 | Grade C (operation) / Grade D (at rest) | Component preparation, closed processing |
| Unclassified | — | Grade D (operation) | Warehouse, offices |

### Cell Therapy Facility Typical Layout:
```
┌────────────────────────────────────────────┐
│  Grade D (ISO 8)                           │
│  ┌──────────────────────────────────┐      │
│  │  Grade C (ISO 7/8)              │      │
│  │  ┌────────────────────────┐     │      │
│  │  │  Grade B (ISO 5/7)    │     │      │
│  │  │  ┌──────────────┐     │     │      │
│  │  │  │  Grade A     │     │     │      │
│  │  │  │  (ISO 5)     │     │     │      │
│  │  │  │  BSC / LAF   │     │     │      │
│  │  │  └──────────────┘     │     │      │
│  │  └────────────────────────┘     │      │
│  └──────────────────────────────────┘      │
│  Material airlock  │  Personnel airlock     │
└────────────────────────────────────────────┘
```

---

## 5. Environmental Monitoring (EM) Requirements

### Viable Monitoring — Alert / Action Limits (EU GMP Annex 1)

| Grade | Settle plates (CFU/4hr) | Contact plates (CFU/plate) | Air sample (CFU/m3) |
|:-----:|:-----------------------:|:--------------------------:|:-------------------:|
| A | < 1 | < 1 | < 1 |
| B | 5 | 5 | 10 |
| C | 50 | 25 | 100 |
| D | 100 | 50 | 200 |

### Non-viable Particle Monitoring:
- Grade A/B: continuous monitoring during operations
- Grade C/D: periodic monitoring per EM plan
- Trend analysis: monthly review of all EM data

### EM Program Design:
1. Risk-based sampling locations (near product exposure points)
2. Defined sampling frequency + sample size
3. Alert limits (early warning) + Action limits (investigation required)
4. Trend analysis + annual review
5. Out-of-limit investigation + CAPA

---

## 6. Key QC Tests for Cell Therapy Products

### In-Process Controls:
| Test | Purpose | Method |
|------|---------|--------|
| Cell count + viability | Yield monitoring | Trypan blue, automated counter |
| Morphology | Visual confirmation | Microscopy |
| pH, glucose, lactate | Media condition | Biochemistry analyzer |

### Release Testing:
| Test | Purpose | Standard/Specification |
|------|---------|----------------------|
| **Sterility** | No microbial contamination | USP <71> / Ph.Eur. 2.6.1 (14-day test) |
| **Mycoplasma** | No mycoplasma | USP <63> / Ph.Eur. 2.6.7 (PCR rapid: <24hr) |
| **Endotoxin** | No pyrogen | USP <85> LAL / Ph.Eur. 2.6.14 (< 5 EU/kg) |
| **Identity** | Correct cell type | Flow cytometry: CD73+/CD90+/CD105+/CD45- |
| **Viability** | Cells alive | >= 70% viable (ISCT recommendation) |
| **Cell count** | Dose accuracy | Total nucleated cells per dose |
| **Potency** | Functional activity | Immunomodulation / differentiation assay |
| **Karyotype** | Genetic stability | G-banding or array CGH |
| **Adventitious agents** | Viral safety | PCR panel per ICH Q5A(R2) |

### Exosome-Specific Release Testing (per MISEV2023):
| Test | Purpose | Method |
|------|---------|--------|
| Particle count + size | Characterization | NTA (NanoSight) or MRPS (Spectradyne) |
| Protein markers | Identity | Western blot / flow: CD63, CD81, CD9 |
| Total protein | Concentration | BCA assay |
| Morphology | Vesicle confirmation | TEM or cryo-EM |
| Sterility + endotoxin | Safety | Same as cell therapy |
| Potency | Functional activity | Product-specific functional assay |

---

## References / เอกสารอ้างอิงหลัก

- EU GMP Annex 1 (2022), Annex 2A (ATMP)
- FDA 21 CFR 1271, 210/211, Part 11
- PIC/S PE 009-16
- ISO 14644-1/-2 (2015)
- PDA TR-13 (EM), TR-75 (Cell Therapy GMP), TR-80 (Data Integrity)
- ISPE Cell Therapy Facilities GPG (2019)
- MISEV2023 (Welsh et al. 2024)
- ISCT MSC Minimal Criteria (Dominici 2006)

---

*Biotech Lab CEO Agent — GMP Standards Overview v1.0*
