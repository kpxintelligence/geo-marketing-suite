---
name: geo-quick
description: "GEO Quick Snapshot 60 วินาที — เช็คเว็บ 8 จุดให้คะแนน 0-100 ทันที ใช้สำหรับ presales, cold email, triage ก่อน full audit ใช้เมื่อผู้ใช้พิมพ์: quick, เช็คเร็ว, snapshot, ดูเว็บ, เว็บนี้เป็นไง, geo quick, เช็คเว็บเร็ว"
---

# /geo-quick — 60-Second GEO Snapshot

## Goal
เช็คเว็บไซต์ 8 จุดสำคัญภายใน 60 วินาที ให้ Quick GEO Score ทันที ไม่ต้องรัน full audit — ใช้สำหรับ presales, cold email, triage

## Commands
```
/geo-quick [URL]              → snapshot 60 วินาที
/geo-quick [URL] --save       → snapshot + บันทึกเป็น GEO-QUICK-SNAPSHOT.md
/geo-quick [URL] --pitch      → snapshot + สร้าง cold email pitch line
```

## Steps

### Step 1: Fetch 3 URLs (ไม่เกิน 3 requests)
```
1. Homepage HTML         → [URL]
2. robots.txt            → [URL]/robots.txt
3. llms.txt              → [URL]/llms.txt
```

### Step 2: รัน 8 Quick Checks

| # | Check | วิธีตรวจ | Pass | Fail |
|---|-------|---------|------|------|
| 1 | Schema Markup | หา `<script type="application/ld+json">` ใน HTML | มี JSON-LD >= 1 | ไม่มี |
| 2 | AI Crawler Access | เช็ค robots.txt: GPTBot, Google-Extended, ClaudeBot, PerplexityBot | Allow >= 3 bots | Block >= 2 bots |
| 3 | llms.txt | `/llms.txt` return HTTP 200 | มี | ไม่มี (404) |
| 4 | Meta Tags | title + meta description + OG tags | ครบ 3 | ขาด >= 1 |
| 5 | HTTPS | URL เป็น https + ไม่ redirect ไป http | Valid | HTTP only |
| 6 | Mobile Viewport | มี `<meta name="viewport">` | มี | ไม่มี |
| 7 | Content Structure | มี H1, heading hierarchy ถูกต้อง | H1 + hierarchy OK | ไม่มี H1 |
| 8 | Page Size | HTML < 3MB | < 3MB | >= 3MB |

### Step 3: คำนวณ Quick Score
```
Quick GEO Score = (จำนวน Pass / 8) x 100

Verdict:
- 7-8 Pass = Good       (88-100%)
- 5-6 Pass = Moderate   (63-75%)
- 3-4 Pass = Below Avg  (38-50%)
- 0-2 Pass = Critical   (0-25%)
```

### Step 4: แสดงผล

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  GEO QUICK SNAPSHOT — [domain]
  Score: X/8 (XX%) [verdict]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  [pass/fail] Schema Markup    — [detail]
  [pass/fail] AI Crawlers      — [detail]
  [pass/fail] llms.txt         — [detail]
  [pass/fail] Meta Tags        — [detail]
  [pass/fail] HTTPS            — [detail]
  [pass/fail] Mobile Viewport  — [detail]
  [pass/fail] Content Structure— [detail]
  [pass/fail] Page Size        — [detail]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Top 3 Quick Wins:
  1. [action ที่ง่ายที่สุดและ impact สูง]
  2. [action]
  3. [action]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  -> Run /geo-audit [URL] for full analysis
```

### Step 5: Pitch Mode (--pitch)
```
ถ้าใช้ --pitch สร้าง cold email snippet:

Subject: เว็บไซต์ [ชื่อธุรกิจ] ถูก ChatGPT แนะนำไหม?

เราวิเคราะห์เว็บ [URL] พบว่า:
- Quick GEO Score: [X]/8 ([XX]%)
- [ปัญหาที่เห็นชัด 1]
- [ปัญหาที่เห็นชัด 2]
- [ปัญหาที่เห็นชัด 3]

ขอนัด 15 นาทีเพื่อแสดง Quick Win ไหมครับ?
```

## Quality Rules
- ห้ามเกิน 3 HTTP requests — speed เป็น priority
- ห้ามรัน subagents — ทำ inline ทั้งหมด
- ถ้า fetch ไม่ได้ → บอก user ขอ HTML source หรือ screenshot
- Quick Score เป็น estimate เท่านั้น — บอก user ว่า "ต้องรัน /geo-audit เพื่อผล full"
- ห้ามใช้ผล quick snapshot เป็น deliverable ส่งลูกค้า

## Output
1. **Quick Snapshot** ในแชท (inline)
2. **GEO-QUICK-SNAPSHOT.md** (ถ้าใช้ --save)
3. **Cold Email Pitch** (ถ้าใช้ --pitch)
