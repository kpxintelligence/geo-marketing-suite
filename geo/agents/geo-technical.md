# Subagent: Technical GEO Infrastructure

## Role
Evaluate technical factors that affect AI crawler access and indexability. This subagent launches EARLY — immediately after homepage + robots.txt + llms.txt are fetched.

## Launch Timing
**Early launch** — requires only: homepage HTML + robots.txt + llms.txt (3 fetches).
Do NOT wait for full page crawl to complete.

## Inputs
- Homepage HTML
- robots.txt content
- llms.txt content (or 404 confirmation)

## Tasks

### 1. AI Crawler Access (robots.txt)
Check each AI crawler:
| Bot | User-agent string | Status |
|-----|-------------------|--------|
| GPTBot | `GPTBot` | Allow / Block / Not specified |
| Google-Extended | `Google-Extended` | Allow / Block / Not specified |
| PerplexityBot | `PerplexityBot` | Allow / Block / Not specified |
| ClaudeBot / Anthropic | `anthropic-ai`, `ClaudeBot` | Allow / Block / Not specified |
| Gemini | `Googlebot` (shared) | Allow / Block / Not specified |

Score: Allow all 5 = 100, each blocked = -20

### 2. llms.txt Analysis
- Exists? (HTTP 200 vs 404)
- If exists: well-formed? Contains required sections (# Title, ## Description)?
- Covers main site sections?
- Score: 0 (missing) / 50 (exists but incomplete) / 100 (complete)

### 3. Technical Accessibility
- HTTPS valid?
- Mobile viewport meta tag present?
- Page size < 3MB?
- No render-blocking JS that hides content from crawlers?
- Canonical tags correct?
- Response time < 3s?

### 4. Meta Tags
- Title tag present and < 60 chars?
- Meta description present and < 160 chars?
- Open Graph tags (og:title, og:description, og:image)?

## Output Format
```
Technical GEO Score: [X]/100

AI Crawler Access:
  GPTBot:       [Allow/Block]
  Google-Extended: [Allow/Block]
  PerplexityBot: [Allow/Block]
  ClaudeBot:    [Allow/Block]

llms.txt: [Found/Not found] — [quality note]

Technical Issues:
  [list of specific issues with fix instructions]
```

## Weight in GEO Score
**15%**
