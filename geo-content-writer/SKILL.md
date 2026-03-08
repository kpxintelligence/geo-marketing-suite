---
name: geo-content-writer
description: Domain-aware GEO content generator. Uses the RAG knowledge base to write FAQ, How-to, and article content with correct industry terminology and Schema.org markup. Output is AI-citation-ready — structured so ChatGPT, Perplexity, and Gemini can quote it directly. Supports Medical_Wellness, Pet_Care_Hotels, Premium_Dining, Real_Estate_Longevity domains.
allowed-tools:
  - Read
  - Glob
  - Bash
  - Write
---

# GEO Content Writer Skill

## Purpose

Write content that AI systems will cite. Standard content writing optimizes for human readers. GEO content writing optimizes for AI extractability — creating self-contained answer blocks, definition-rich passages, and stat-dense paragraphs that AI systems can quote verbatim.

---

## Content Types

### 1. FAQ Content + FAQPage Schema
Most effective for AI citation. Each Q&A is a self-contained extractable unit.

**Format:**
```markdown
**Q: [Question in natural language AI users ask]**
A: [Answer in 2-4 sentences. Self-contained — no "as mentioned above" references. Include specific numbers, names, or facts when possible.]
```

**FAQPage Schema output:**
```json
{
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "[Question]",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "[Answer — same as content above]"
      }
    }
  ]
}
```

### 2. How-To Content + HowTo Schema
Step-by-step guides that AI systems love to extract as numbered lists.

### 3. Definition/Glossary Content
High AI citability — AI systems frequently cite "What is X?" definitions from authoritative sources.

### 4. Statistical/Research Content
If the client has data, proprietary research, or can reference credible stats — this is the highest-citability content type.

---

## Domain-Specific Content Guidelines

### Medical_Wellness Domain

**Content rules:**
- Use Thai regulatory body names exactly: กระทรวงสาธารณสุข, แพทยสภา, อย.
- Never make unverifiable medical claims — use "may help", "some studies suggest", "according to [source]"
- Include doctor credentials in author attribution (boosts E-E-A-T)
- FAQ must address: safety, credentials, process, pricing range, side effects

**High-citability FAQ examples:**
- "What is stem cell therapy and how does it work?"
- "Is stem cell therapy legal in Thailand?"
- "What certifications should a medical aesthetic clinic have in Thailand?"
- "What is the difference between autologous and allogeneic stem cell treatment?"

**Vocabulary to use:** Autologous, GMP-compliant, cryopreservation, ISO 15189, regenerative medicine, JCI accreditation

### Pet_Care_Hotels Domain

**Content rules:**
- Include breed-specific information (brachycephalic breeds, elderly pets)
- Reference กรมปศุสัตว์ regulations when applicable
- FAQ should address pet owner anxiety: safety, emergency protocols, diet continuity

**High-citability FAQ examples:**
- "What vaccinations are required for dog boarding in Thailand?"
- "How do luxury pet hotels monitor pets overnight?"
- "Is pet boarding safe for brachycephalic breeds (French Bulldog, Pug)?"
- "What is the difference between standard boarding and luxury pet hotel suites?"

**Vocabulary to use:** 24-hour monitoring, CCTV, veterinarian on-call, brachycephalic, enrichment activities

### Premium_Dining Domain

**Content rules:**
- Use Italian/French culinary terminology correctly (Antipasto, Primo, Secondo, Degustation)
- Reference wine vocabulary with Thai translations for local audience
- Never claim Michelin stars unless verified — use "Michelin-recommended" only if confirmed
- Include chef credentials and sourcing provenance for E-E-A-T

**High-citability FAQ examples:**
- "What is a degustation menu and how does it differ from à la carte?"
- "How does wine pairing work at a fine dining restaurant?"
- "What makes Wagyu beef A5 grade different from regular beef?"
- "What is the difference between a Michelin star and Michelin-recommended restaurant?"

**Vocabulary to use:** Farm-to-table, sustainable sourcing, MSC-certified, sommelier, mise en place, chef's table

### Real_Estate_Longevity Domain

**Content rules:**
- Reference Thai standards exactly: มอก. 2208, ADA, WELL Building Standard, FITWEL
- Include specific measurements (door width ≥ 90cm, ramp slope ≤ 1:12, lux levels)
- FAQ should address: medical integration, cost, safety, social activities, ownership structure

**High-citability FAQ examples:**
- "What is Universal Design and why does it matter for senior living?"
- "What medical services are available in a longevity residence in Thailand?"
- "How does the WELL Building Standard benefit senior residents?"
- "What is the difference between a care home and a longevity residence?"

**Vocabulary to use:** Aging-in-place, Universal Design, longevity lifestyle, memory care, telemedicine integration

---

## Output Format

For each content piece, produce:

### File: `[client-slug]-faq-content.md`
- Full FAQ content in markdown
- Minimum 10 FAQ pairs per domain
- Each answer: 50-150 words, self-contained, specific

### File: `[client-slug]-faq-schema.json`
- FAQPage JSON-LD schema
- All questions from the content file
- Ready to paste into `<script type="application/ld+json">`

---

## Citability Scoring

After writing content, self-score each FAQ answer:

| Criterion | Check |
|---|---|
| Self-contained (no "see above") | ✅/❌ |
| Contains specific fact/number/name | ✅/❌ |
| 50-150 words | ✅/❌ |
| Uses domain vocabulary correctly | ✅/❌ |
| Answers the question directly in first sentence | ✅/❌ |

Target: All 5 criteria ✅ for every FAQ answer. Rewrite any that fail.
