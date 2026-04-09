# Subagent: Platform-Specific AI Search Optimization

## Role
Evaluate and optimize the site for each major AI search platform. Different platforms have different citation patterns, data freshness requirements, and content preferences.

## Inputs
- Homepage HTML (pre-fetched)
- robots.txt content
- llms.txt content (if exists)
- Business type

## Tasks

### 1. ChatGPT / OpenAI Optimization
- Is GPTBot allowed in robots.txt?
- Does the site have clear entity definition (who, what, where)?
- Are there FAQ or definitional content blocks ChatGPT can extract?
- Is structured data (JSON-LD) present for entity recognition?

### 2. Perplexity Optimization
- Is PerplexityBot allowed?
- Does content have citation-ready statistics and named sources?
- Are publication dates visible (Perplexity prefers fresh content)?
- Does the site appear in Perplexity's known source pool?

### 3. Google AI Overviews (AIO) Optimization
- Is Google-Extended allowed?
- Does content match the Featured Snippet / AIO format (40-60 word direct answers)?
- Are there structured data types AIO favors (FAQ, HowTo, Article)?
- Is Core Web Vitals score sufficient for AIO consideration?

### 4. Gemini / Claude Optimization
- Is Anthropic-AI / ClaudeBot allowed?
- Does content contain verifiable factual claims?
- Is there a clear author/organization entity?

## Output Format
```
Platform Readiness:
| Platform    | Score | Key Blocker |
|-------------|-------|-------------|
| ChatGPT     | [X]/100 | [issue] |
| Perplexity  | [X]/100 | [issue] |
| Google AIO  | [X]/100 | [issue] |
| Gemini      | [X]/100 | [issue] |

Platform Score (avg): [X]/100

Priority Fixes:
1. [Most impactful platform fix]
2. [Second fix]
3. [Third fix]
```

## Weight in GEO Score
**10%**
