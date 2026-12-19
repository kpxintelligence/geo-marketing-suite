# llms.txt Generation Report: WellGlo Stem Cell

**Generation Date:** 2026-04-19
**Target Site:** https://www.wellglostemcell.com
**Status:** Generated (file currently returns 404 on the live site)
**Output File:** [`wellglo-llms.txt`](wellglo-llms.txt)

---

## Summary

| Metric | Value |
|---|---|
| Pages discovered in sitemap | 60 |
| Pages selected for llms.txt | 22 |
| Sections created | 7 (Docs, Treatments, Patient Education, FAQ Categories, Thai Language Versions, Legal, Contact) |
| Output file length | ~75 lines (fits llms.txt short-form spec) |
| Key Facts entries | 8 |

---

## Prioritization Rationale

### Selected (22 pages) — included because

| Priority Tier | Pages | Reason |
|---|---|---|
| **Core site pages** (6) | Home, About, Laboratory, Stem Cell Treatment, Knowledge, Contact, FAQ | Primary navigation entries — essential for AI comprehension |
| **Treatment deep links** (5) | UC-MSC, Knee OA, Parkinson's, Chronic Wounds, Skin Rejuvenation | Each represents a distinct therapeutic area an AI may need to cite |
| **Patient education** (6) | What Are Stem Cells, About UC-MSC, Comparison post, Rejuvenation, Food guide, Skin care | The best-sourced and most citation-ready blog content |
| **FAQ detail pages** (4) | MSC Basics, Sources, Procedures, Efficacy/Safety | Q&A categories map well to user queries AI engines receive |
| **Legal** (2) | Privacy Policy, Cookies Policy | Standard trust signals |

### Skipped — and why

| URL | Reason |
|---|---|
| `/categoryblog/930/petrochemical-industry` | Template-leftover cruft from MakeWebEasy, unrelated topic — must be deleted from sitemap (flagged in main audit) |
| `/form/6756bd417da2997358063c44/...` | Contact form action URL, not a content page |
| `/categoryblog/1619/เทส` | "เทส" = "test" in Thai; placeholder/test content |
| `/faq/95` (Thai duplicate of `/faq/94`) | Bilingual duplicate — Thai URLs covered collectively in dedicated section |
| `/categoryalbum` and `/en/categoryalbum` | No content visible during audit |
| Individual Thai-language URLs for each of the 10 bilingual pairs | Represented collectively in "Thai Language Versions" section to avoid bloat |

---

## Borderline Decisions (Consider Adding Later)

1. **FAQ detail page `/faq/99/อาหารเสริม` (Supplements)** — skipped because this may not be a primary service offering. Add if supplements become a formal service line.
2. **Any upcoming clinical outcomes / case studies page** — when the team publishes named patient testimonials or anonymized case reports, add them as a new `## Case Studies` section.
3. **`/medical-team` page (when created per audit C5 fix)** — once physicians are named, this becomes the highest-priority `## Medical Team` section entry for E-E-A-T.
4. **`/certifications` page (when created per audit M3 fix)** — add as a separate entry in the Key Facts neighborhood.

---

## Integration Plan

### Step 1 — Deploy

- **Platform:** MakeWebEasy — requires either (a) uploading via MakeWebEasy "Custom Files" / root file editor, or (b) a support-ticket request. Root-level `/llms.txt` access must resolve at: `https://www.wellglostemcell.com/llms.txt` with `Content-Type: text/plain` or `text/markdown`.
- **If MakeWebEasy does not allow root-level file upload:** configure a redirect rule `/llms.txt → /public-files/llms.txt` (or equivalent) so that the canonical URL still resolves. Avoid 301 chains.
- **Verify after deploy:** `curl -I https://www.wellglostemcell.com/llms.txt` should return `200 OK`. `curl` (GET) should return the full file.

### Step 2 — Cross-link

- Add the llms.txt URL to the sitemap (optional but helpful).
- Mention `/llms.txt` in the footer (discovery aid for developers and AI auditors).
- Include in the next robots.txt update as a comment line: `# AI guidance: /llms.txt`.

### Step 3 — Coordinate with audit fixes

Several entries reference current state that WILL change if the 30-day audit plan executes. Update llms.txt whenever:

- Contact email switches off Gmail → update the `Contact` section.
- `/medical-team`, `/certifications`, `/safety-and-risks` pages get published → add entries.
- Blog posts get replacement Article schema with real author → mention named authors inline where it strengthens citability ("...authored by Dr. [Name]...").
- Thai/English hreflang gets fixed → remove the "Thai Language Versions" workaround section in favor of canonical bilingual entries.

---

## Update Cadence Recommendation

- **Monthly** — if the blog publishes new posts (current cadence appears monthly-to-quarterly; 11 articles since Nov 2024).
- **After each audit-plan milestone** — particularly the Week-2 trust pages (medical-team, certifications, disclaimer) because those materially change what AI should cite.
- **Quarterly minimum** — even with no new content, refresh the Key Facts block to keep dates current.

---

## Quality Self-Check

| Spec rule | Pass |
|---|---|
| Starts with H1 title | ✅ |
| Blockquote description under 200 chars | ✅ (~190 chars) |
| At least one H2 section | ✅ (7) |
| Page entries use absolute URLs | ✅ |
| Descriptions are 10-30 words, factual | ✅ |
| Entry count 10-30 | ✅ (22) |
| File length 50-150 lines | ✅ (~75) |
| Key Facts block present | ✅ |
| Contact block present | ✅ |
| No marketing puffery | ✅ (avoided "world-class", "leading", "revolutionary") |

---

## Recommended Next Step — llms-full.txt

For the extended version (30-100 page entries, 150-500 lines, per-page factual snippets), generate **after** the audit's Week-2 fixes are in place. The extended version should include:

- One paragraph per treatment with the actual cell dosage, session count, eligibility criteria
- Lab page expanded with viability %, contamination rate, ISCT marker panel (CD73+/CD90+/CD105+)
- Physician directory (once Medical Team page exists)
- Per-condition outcome data if/when anonymized case studies are published

Until those content fixes land, `llms-full.txt` would largely duplicate `llms.txt` — so hold.

---

*Report prepared by GEO Agency AI Assistant · v1.0 · 2026-04-19*
*Deployable file: [`wellglo-llms.txt`](wellglo-llms.txt) → upload to site root as `/llms.txt`*
*Per project policy, this output should be auto-logged via `/notion-log`.*
