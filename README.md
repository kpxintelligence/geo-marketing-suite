# GEO + Marketing Agency Suite

AI-powered agency toolkit built as **Claude Code skills** for running a full-service GEO (Generative Engine Optimization) and Digital Marketing agency.

## What's Inside

### 🔍 GEO Skills (18 skills)
Optimize websites for AI-powered search engines (ChatGPT, Perplexity, Gemini, Google AI Overviews).

| Skill | Purpose |
|---|---|
| `geo` | Main orchestrator — routes to sub-skills |
| `geo-audit` | Full GEO+SEO audit with parallel subagent delegation |
| `geo-onboarding` | Client intake and project setup |
| `geo-citability` | AI citability scoring and optimization |
| `geo-crawlers` | AI crawler access analysis (robots.txt, meta tags) |
| `geo-llmstxt` | llms.txt generation and validation |
| `geo-schema` | Schema.org structured data audit and generation |
| `geo-technical` | Technical SEO with GEO-specific checks |
| `geo-content` | Content quality and E-E-A-T assessment |
| `geo-brand-mentions` | Brand mention and authority scanning |
| `geo-platform-optimizer` | Platform-specific AI search optimization |
| `geo-competitor` | Competitor intelligence and gap analysis |
| `geo-content-writer` | Domain-aware GEO content generation |
| `geo-monitor` | AI citation monitoring over time |
| `geo-multilang` | Bilingual Thai+English schema and content |
| `geo-rag` | Multi-domain RAG knowledge routing |
| `geo-report` | Markdown GEO report generator |
| `geo-report-pdf` | Professional PDF report with gauges and charts |

### 📈 Marketing Skills (16 skills)
Full digital marketing workflow from audit to execution.

| Skill | Purpose |
|---|---|
| `market` | Main orchestrator — routes to sub-skills |
| `market-audit` | Marketing audit orchestrator |
| `market-onboarding` | Client intake and project setup |
| `market-ads` | Ad creative and copy generation |
| `market-brand` | Brand voice analysis and guidelines |
| `market-competitors` | Competitive intelligence analysis |
| `market-copy` | Copywriting analysis and generation |
| `market-emails` | Email sequence generation |
| `market-funnel` | Sales funnel analysis and optimization |
| `market-landing` | Landing page CRO analysis |
| `market-launch` | Product/service launch playbook |
| `market-proposal` | Client proposal generator |
| `market-report` | Markdown marketing report generator |
| `market-report-pdf` | Professional PDF marketing report |
| `market-seo` | SEO content audit |
| `market-social` | Social media content calendar |

### 🛠 Agency Operations (8 skills)
| Skill | Purpose |
|---|---|
| `client-manager` | Agency CRM and client portfolio management |
| `implementation-orchestrator` | Turn audit findings into sprint-based plans |
| `skill-evolution` | Continuous learning and improvement system |
| `knowledge-updater` | Update domain knowledge base from client engagements |
| `slack-notifications` | Slack integration for team and client notifications |
| `discord-notifications` | Discord integration for internal team coordination |
| `flowaccount-billing` | FlowAccount invoicing and payment tracking |
| `agency-automations` | Workflow automation orchestrator |

### 📚 Knowledge Base (`_evolution/`)
Institutional memory that persists across engagements:
- **Bug log** — tracked issues with root cause and fix
- **Lessons** — indexed insights from real client work
- **Patterns** — what works, what fails, client preferences
- **Changelog** — system evolution history

## Key Features

- **Bilingual support** — Thai + English reports and content
- **Evidence-based scoring** — clients can verify findings independently
- **Professional PDF reports** — score gauges, charts, color-coded tables
- **Domain-aware RAG** — Medical, Pet Care, Dining, Real Estate knowledge
- **Client lifecycle management** — from lead to renewal
- **Continuous improvement** — learns from every engagement
- **Slack + Discord** — automated team notifications and client alerts
- **FlowAccount** — Thai accounting integration for invoicing and payments
- **Workflow automation** — event-driven notifications and scheduled tasks

## Tech Stack

- **Claude Code** skills framework
- **ReportLab** for PDF generation
- **Python 3** for scripts
- Bilingual fonts: Sathu (body) + Krungthep (headings) for Thai

## Installation

1. Clone this repo into `~/.claude/skills/`:
   ```bash
   git clone git@github.com:ballbadboy/geo-marketing-suite.git ~/.claude/skills-repo
   cp -R ~/.claude/skills-repo/* ~/.claude/skills/
   ```

2. Install Python dependencies:
   ```bash
   pip install reportlab requests beautifulsoup4 lxml
   ```

3. Use in Claude Code:
   ```
   /geo-audit https://example.com
   /market-audit https://example.com
   /geo-report-pdf
   /client-manager dashboard
   ```

## License

Private — All rights reserved.
