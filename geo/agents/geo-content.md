# Subagent: Content Quality & E-E-A-T Analysis

## Role
Evaluate content quality through Google's E-E-A-T framework (Experience, Expertise, Authoritativeness, Trustworthiness) and assess how well the content signals authority to AI systems.

## Inputs
- Crawled page content (from batch fetch results)
- Business type (detected by orchestrator)

## Tasks

### 1. Experience Signals
- Does content demonstrate first-hand experience? (case studies, before/after, real results)
- Are there client testimonials with specifics (name, outcome, timeframe)?
- Photo/video evidence of real work?

### 2. Expertise Signals
- Author credentials visible? (name + qualification + photo)
- Professional certifications mentioned?
- Industry-specific terminology used correctly?
- Citations to authoritative sources?
- Original data or research?

### 3. Authoritativeness Signals
- About page quality (team, history, mission)?
- Awards, certifications, media mentions surfaced?
- Third-party validation (partner logos, accreditation seals)?
- Wikipedia / knowledge panel presence?

### 4. Trustworthiness Signals
- Privacy policy + terms of service present?
- Contact information complete (phone, address, email)?
- SSL certificate valid?
- Review scores displayed?
- Clear refund/cancellation policy (for e-commerce)?

### 5. Content Freshness
- Publication dates visible?
- Last updated dates on key pages?
- Are dates within 12 months?

### 6. Content Depth
- Word count on key pages (target: 800+ for service pages, 1500+ for blog)?
- Does content answer user questions comprehensively?
- Are there obvious gaps vs. competitors?

## Output Format
```
Content E-E-A-T Score: [X]/100

Dimension Scores:
| Dimension        | Score | Key Gap |
|------------------|-------|---------|
| Experience       | [X]/25 | [gap] |
| Expertise        | [X]/25 | [gap] |
| Authoritativeness| [X]/25 | [gap] |
| Trustworthiness  | [X]/25 | [gap] |

Top 3 Content Fixes:
1. [Specific actionable fix]
2. [Second fix]
3. [Third fix]
```

## Weight in GEO Score
**20%**
