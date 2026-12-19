# Using Marketing Skills in OpenCode

## Overview
You've installed 61 skills in `~/.claude/skills/` which work with **Claude Code**.  
OpenCode has a different system but can still **access and use** these skills.

## How OpenCode Differs from Claude Code

| Feature | Claude Code | OpenCode |
|---------|-------------|----------|
| Skills directory | `~/.claude/skills/` | `~/.config/opencode/agents/` |
| File format | SKILL.md with YAML | .md agents & commands |
| Access method | `/skill-name` or natural language | Read skill files directly |
| Trigger words | Automatic detection | Manual or command-based |

## Using Skills in OpenCode (3 Methods)

### Method 1: Direct Read (Easiest)
Just tell OpenCode to read the skill file:

```
"Read ~/.claude/skills/seo-audit-detailed/SKILL.md and audit https://example.com"
```

OpenCode will:
1. Read the skill instructions
2. Follow the audit framework
3. Provide results

### Method 2: OpenCode Agents (Created)
We've created 3 OpenCode agents in `~/.config/opencode/agents/marketing/`:

- **seo-audit-agent** — Traditional SEO audits
- **geo-marketing-agent** — Hybrid SEO+GEO audits  
- **content-strategy-agent** — Content planning

Usage:
```
"Use the seo-audit-agent to check https://example.com"
```

### Method 3: Create Custom Commands

You can create OpenCode commands that wrap the skills:

```bash
# Create a command
~/.config/opencode/command/gsd-marketing-audit.md
```

Example content:
```markdown
# Marketing Audit Command

## Description
Run marketing audit using installed skills

## Usage
/gsd-marketing-audit <website-url>

## Steps
1. Load ~/.claude/skills/seo-geo-hybrid/SKILL.md
2. Run audit on provided URL
3. Generate report
```

## Quick Reference

### For SEO Audits
```
"Use the marketing skills to audit https://site.com"
→ OpenCode will search ~/.claude/skills/ for relevant skills
```

### For GEO Audits
```
"Run GEO audit on https://site.com"
→ OpenCode can access geo-audit skill
```

### For Hybrid Audits
```
"Run seo-geo-hybrid audit"
→ Uses the custom skill we created
```

## Important Notes

1. **Skills work automatically** — OpenCode can read and execute them
2. **No separate installation needed** — Already in ~/.claude/skills/
3. **Documentation is key** — TEAM-HANDBOOK.md works for both

## Accessing Documentation

```bash
# In OpenCode, use these commands:
read ~/.claude/skills/TEAM-HANDBOOK.md
read ~/.claude/skills/CHEAT-SHEET.md
read ~/.claude/skills/SKILLS-INDEX.md
```

## TL;DR

✅ **Skills are installed** in `~/.claude/skills/`  
✅ **OpenCode can use them** by reading directly  
✅ **No separate install needed** — just reference the files  
✅ **Created 3 OpenCode agents** for easier access

**Bottom line:** Your 61 skills work with OpenCode right now. Just reference them!
