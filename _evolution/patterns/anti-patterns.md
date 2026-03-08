# Anti-Patterns — Things That Fail

**Last updated:** 2026-03-09

## Thai Font Rendering
1. **Thonburi font in ReportLab** — Thai vowels and tone marks positioned incorrectly (broken composition)
2. **Ayuthaya font in ReportLab** — Same character composition issues as Thonburi
3. **Same pt size for Thai and English** — Thai fonts (Sathu/Krungthep) render visually smaller; always add +3-4pt

## Client Communication
1. **Dumping all questions at once** — Clients feel overwhelmed; ask 2-3 at a time conversationally
2. **Criticizing current marketing** — "Your website is terrible" kills deals; frame as opportunities
3. **Fabricating client data** — Never guess reviews, certifications, or credentials; mark as "PENDING"

## Workflow
1. **Audit before onboarding** — Audit without client context produces generic findings; always onboard first
2. **Separate GEO and Marketing profiles** — Creates duplicate data; use shared `clients/[slug]/` folder
3. **No implementation tracking** — Audit findings that sit in a report never get executed; always create implementation plan
