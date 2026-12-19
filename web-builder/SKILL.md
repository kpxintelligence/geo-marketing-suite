---
name: web-builder
description: >
  AI Web Builder — สร้างเว็บไซต์ครบวงจรด้วย AI ตั้งแต่ดึง branding จากเว็บเดิม,
  สร้างภาพ 3D/แอนิเมชัน, สร้างเว็บไซต์พร้อม scroll-driven animation,
  deploy ขึ้น GitHub + Vercel, และทำ SEO audit
  ใช้เมื่อผู้ใช้พิมพ์: /web-builder, สร้างเว็บ, build website, web builder,
  สร้างเว็บไซต์, ทำเว็บ, website project, เว็บใหม่, clone website,
  scroll animation, deploy vercel, brand extraction
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, WebFetch, WebSearch, Agent
---

# AI Web Builder — Full Pipeline Skill

> สร้างเว็บไซต์ครบวงจรด้วย AI: Brand → Assets → Build → Deploy → SEO
> ทำทุกอย่างในที่เดียว ไม่ต้องสลับ skill

---

## Quick Reference

| Command | What It Does |
|---------|-------------|
| `/web-builder` | เริ่ม pipeline ใหม่ทั้ง 5 ขั้นตอน (interactive) |
| `/web-builder brand <url>` | ขั้น 1: ดึง branding จาก URL |
| `/web-builder assets` | ขั้น 2: สร้าง prompt สำหรับภาพ 3D + animation |
| `/web-builder build` | ขั้น 3: สร้างเว็บไซต์ + scroll animation |
| `/web-builder deploy` | ขั้น 4: deploy ขึ้น GitHub + Vercel |
| `/web-builder seo` | ขั้น 5: SEO audit + action plan |
| `/web-builder scaffold <url>` | ดูดโครงสร้าง HTML จากเว็บเดิมมาปรับ |
| `/web-builder status` | ดูสถานะ pipeline ปัจจุบัน |

---

## Pipeline Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    AI WEB BUILDER PIPELINE                    │
│                                                             │
│  ① Brand Extract ──→ ② 3D Assets ──→ ③ Build Website       │
│       (firecrawl)     (Nano Banana)    (Anti-Gravity)       │
│                                             │               │
│                    ⑤ SEO Audit ←── ④ Deploy                 │
│                    (Claude Code)    (GitHub + Vercel)        │
└─────────────────────────────────────────────────────────────┘
```

---

## ขั้นตอนที่ 1: Brand Identity Extraction

### เป้าหมาย
ดึงข้อมูลอัตลักษณ์แบรนด์จากเว็บไซต์เป้าหมาย เพื่อนำไปสร้างเว็บใหม่ให้สอดคล้อง

### วิธีทำ

1. **ถามผู้ใช้:** URL ของเว็บไซต์เป้าหมาย (หรือชื่อแบรนด์)
2. **ใช้ WebFetch** ดึง HTML จากเว็บไซต์เป้าหมาย
3. **วิเคราะห์และสกัดข้อมูล:**

| ข้อมูล | วิธีหา | ตัวอย่าง |
|---|---|---|
| **สี (Colors)** | หาจาก CSS variables, inline styles, `<meta name="theme-color">` | `#1a73e8`, `#34a853` |
| **ฟอนต์ (Fonts)** | หาจาก `@font-face`, Google Fonts links, `font-family` | `Inter`, `Prompt` |
| **โลโก้ (Logo)** | หาจาก `<img>` ใน `<header>`, `<nav>`, favicon | URL ของโลโก้ |
| **Layout style** | Grid/Flex structure, section patterns | Hero + Cards + CTA |
| **Tone of voice** | วิเคราะห์ headline/tagline text | Professional, Friendly |
| **ภาพอ้างอิง** | Hero images, product photos | URLs |

4. **สร้าง Brand Brief** — บันทึกเป็นไฟล์ `brand-brief.md` ในโฟลเดอร์โปรเจกต์

### Output: brand-brief.md

```markdown
# Brand Brief: {ชื่อแบรนด์}

## Colors
- Primary: {hex}
- Secondary: {hex}
- Accent: {hex}
- Background: {hex}
- Text: {hex}

## Typography
- Heading: {font-family}
- Body: {font-family}
- Size scale: {base size}

## Logo
- URL: {logo url}
- Format: {SVG/PNG}

## Visual Style
- Layout: {description}
- Imagery: {photo style}
- Tone: {brand voice}

## Reference Images
- Hero: {url}
- Products: {urls}
```

### Tips
- ถ้าเว็บเป้าหมายใช้ **Firecrawl MCP** ให้ใช้ firecrawl แทน WebFetch เพราะดึงได้ละเอียดกว่า
- ดึง **CSS variables** (`:root { --color-primary: ... }`) ได้ข้อมูลสีที่แม่นที่สุด
- ดู `<link rel="preconnect" href="https://fonts.googleapis.com">` เพื่อหา Google Fonts

---

## ขั้นตอนที่ 2: 3D Assets & Animation Generation

### เป้าหมาย
สร้าง prompt สำหรับทำภาพ 3D และวิดีโอแอนิเมชัน เพื่อใช้เป็น hero content บนเว็บไซต์

### วิธีทำ

1. **อ่าน brand-brief.md** เพื่อเข้าใจสไตล์แบรนด์
2. **สร้าง Image Prompts** สำหรับ Nano Banana 2 (หรือ AI image gen อื่น):

#### Prompt Template — ภาพแรก (Product Shot)

```
Create a photorealistic 3D render of [product/vehicle/object] with [brand name] branding.
Style: Clean studio lighting, soft shadows, [brand color] accents.
Camera: 3/4 angle, slightly elevated.
Background: Gradient from [brand color light] to [brand color dark].
Resolution: 16:9 aspect ratio, 2K minimum.
Details: Show [specific brand elements like logo placement, color scheme].
```

#### Prompt Template — ภาพที่สอง (Exploded View)

```
Create an exploded/deconstructed view of the same [product/vehicle/object].
All components separated and floating in space, maintaining relative positions.
Same lighting and color scheme as reference image.
Show internal structure and key components labeled.
Style: Technical illustration meets 3D render.
Resolution: 16:9, 2K minimum.
Use reference: [attach first image]
```

3. **สร้าง Video Prompt** สำหรับ Kling 3.0 (หรือ AI video gen อื่น):

#### Prompt Template — Transition Animation

```
Smooth morphing transition from [assembled product] to [exploded view].
Duration: 3-5 seconds.
Camera: Slow orbit around the object.
Motion: Parts gracefully separate and float outward.
Lighting: Consistent studio lighting throughout.
Loop: Seamless loop preferred.
```

4. **บันทึก prompts** เป็นไฟล์ `asset-prompts.md`
5. **แนะนำผู้ใช้** — ให้นำ prompts ไปใช้ใน Nano Banana 2 + Kling 3.0

### Output: asset-prompts.md

```markdown
# Asset Generation Prompts

## Image 1: Product Shot
{prompt}

### Settings
- Tool: Nano Banana 2
- Aspect: 16:9
- Resolution: 2K+
- Style: Photorealistic 3D

## Image 2: Exploded View
{prompt}

### Settings
- Tool: Nano Banana 2
- Reference: Use Image 1
- Aspect: 16:9

## Video: Transition Animation
{prompt}

### Settings
- Tool: Kling 3.0
- Duration: 3-5 seconds
- Format: MP4, loop-ready
```

### Tips
- **สำคัญ:** ต้องบอกผู้ใช้ว่าขั้นตอนนี้ต้องทำนอก Claude Code (ใน Nano Banana / Kling)
- แนะนำให้ **ตั้ง aspect ratio 16:9** เสมอ เพราะเหมาะกับ hero section
- ให้ผู้ใช้ **อัปโหลดภาพ/วิดีโอกลับมา** เมื่อสร้างเสร็จ เพื่อนำไปใช้ในขั้น 3

---

## ขั้นตอนที่ 3: Website Building

### เป้าหมาย
สร้างเว็บไซต์พร้อม scroll-driven animation โดยใช้ Anti-Gravity + Claude Code

### วิธีทำ

#### แบบ A: สร้างใหม่ตั้งแต่ต้น

1. **สร้างโฟลเดอร์โปรเจกต์:**
   ```bash
   mkdir -p ~/Projects/{project-name}/{public,src,styles}
   ```

2. **สร้างโครงสร้างไฟล์:**
   ```
   {project-name}/
   ├── index.html          # หน้าแรก
   ├── public/
   │   ├── images/         # ภาพ 3D, โลโก้
   │   └── videos/         # วิดีโอ animation
   ├── src/
   │   └── main.js         # Scroll animation logic
   ├── styles/
   │   └── main.css        # Styles ตาม brand brief
   └── package.json        # (ถ้าใช้ build tools)
   ```

3. **สร้าง HTML หลัก** ตาม brand brief:
   - Hero section พร้อม video/animation background
   - Scroll-driven sections ที่เปลี่ยนเนื้อหาตาม scroll position
   - Responsive design (mobile-first)
   - ใส่ branding: สี, ฟอนต์, โลโก้

4. **ใส่ Scroll-Driven Animation:**
   - ใช้ CSS `scroll-timeline` + `animation-timeline` (modern approach)
   - หรือ Intersection Observer API (broader support)
   - หรือ GSAP ScrollTrigger (powerful, production-ready)

   ```css
   /* Modern CSS Scroll-Driven Animation */
   @keyframes fade-in {
     from { opacity: 0; transform: translateY(50px); }
     to { opacity: 1; transform: translateY(0); }
   }

   .scroll-section {
     animation: fade-in linear both;
     animation-timeline: view();
     animation-range: entry 0% entry 100%;
   }
   ```

   ```javascript
   /* GSAP ScrollTrigger Alternative */
   gsap.registerPlugin(ScrollTrigger);

   gsap.from('.hero-video', {
     scrollTrigger: {
       trigger: '.hero',
       start: 'top top',
       end: 'bottom center',
       scrub: true
     },
     scale: 1.2,
     opacity: 0
   });
   ```

5. **ใส่วิดีโอ animation** จากขั้น 2:
   ```html
   <section class="hero">
     <video autoplay muted loop playsinline>
       <source src="public/videos/hero-animation.mp4" type="video/mp4">
     </video>
   </section>
   ```

#### แบบ B: Clone จากเว็บเดิม (Scaffold)

1. **ดึงโครงสร้าง HTML** จากเว็บเป้าหมาย:
   ```
   /web-builder scaffold <url>
   ```
2. **ใช้ WebFetch** ดึง HTML ของเว็บต้นฉบับ
3. **สกัดโครงสร้าง** — เอาเฉพาะ layout structure, ลบเนื้อหาเดิม
4. **ใส่เนื้อหาใหม่** + animation ของลูกค้า
5. **ปรับ branding** ตาม brand-brief.md

### Output
- ไฟล์ HTML/CSS/JS ที่พร้อมใช้งาน
- Responsive design
- Scroll-driven animations
- วิดีโอ/ภาพ 3D integrated

### Tips
- **GSAP ScrollTrigger** เป็น library ที่เสถียรที่สุดสำหรับ scroll animation
- ใช้ `<video>` tag กับ `playsinline muted autoplay loop` สำหรับ background video
- ทดสอบ animation บน mobile ด้วย — scroll behavior ต่างจาก desktop
- ถ้าใช้ Anti-Gravity ให้สร้างโปรเจกต์ในนั้นแทนที่จะสร้างไฟล์เอง

---

## ขั้นตอนที่ 4: Deploy (GitHub + Vercel)

### เป้าหมาย
นำเว็บไซต์ขึ้นออนไลน์ผ่าน GitHub + Vercel

### วิธีทำ

#### 4.1 สร้าง GitHub Repository

```bash
# Initialize git
cd ~/Projects/{project-name}
git init
git add .
git commit -m "Initial commit: {project-name} website"

# สร้าง repo บน GitHub (ใช้ gh CLI)
gh repo create {project-name} --public --source=. --push
```

#### 4.2 Deploy บน Vercel

**วิธี A: ผ่าน Vercel CLI**
```bash
# ติดตั้ง Vercel CLI (ถ้ายังไม่มี)
npm i -g vercel

# Deploy
cd ~/Projects/{project-name}
vercel --prod
```

**วิธี B: ผ่าน Vercel MCP (ถ้า config ไว้แล้ว)**
- ใช้ MCP tool เพื่อ deploy อัตโนมัติ
- เชื่อมต่อ GitHub repo → Vercel project

**วิธี C: ผ่าน Anti-Gravity**
- ตั้งค่า MCP ใน Anti-Gravity:
  - GitHub API Token
  - Vercel API Token
- สั่ง deploy จากใน Anti-Gravity โดยตรง

#### 4.3 ตั้งค่าหลัง Deploy

| การตั้งค่า | วิธี |
|---|---|
| Custom domain | Vercel Dashboard → Settings → Domains |
| Analytics | Vercel Dashboard → Analytics → Enable |
| Environment vars | Vercel Dashboard → Settings → Environment Variables |
| Auto-deploy | เชื่อม GitHub → ทุก push จะ deploy อัตโนมัติ |

### Output
- เว็บไซต์ online พร้อมใช้งาน
- URL: `https://{project-name}.vercel.app` (หรือ custom domain)
- Auto-deploy จาก GitHub

### Tips
- ตรวจสอบว่า **`gh` CLI** ติดตั้งและ login แล้ว (`gh auth status`)
- ตรวจสอบว่า **Vercel CLI** login แล้ว (`vercel whoami`)
- ถ้าเป็น static site ไม่ต้อง config อะไรเพิ่ม — Vercel detect อัตโนมัติ
- ถ้าใช้ framework (Next.js, Vite) Vercel จะ config build settings ให้

---

## ขั้นตอนที่ 5: SEO Audit & Optimization

### เป้าหมาย
ตรวจสอบและปรับปรุง SEO ของเว็บไซต์ที่สร้างเสร็จแล้ว

### วิธีทำ

1. **ตรวจสอบ Technical SEO:**

| รายการ | ตรวจอะไร | วิธีแก้ |
|---|---|---|
| Title tags | มีครบทุกหน้า, ไม่ซ้ำกัน, < 60 chars | เพิ่ม `<title>` ที่มี keyword |
| Meta description | มีครบ, < 160 chars, มี CTA | เพิ่ม `<meta name="description">` |
| H1-H6 | มี H1 เดียวต่อหน้า, hierarchy ถูก | ปรับ heading structure |
| Image alt | ทุก `<img>` มี alt text | เพิ่ม descriptive alt |
| Canonical | มี canonical URL | เพิ่ม `<link rel="canonical">` |
| Sitemap | มี sitemap.xml | สร้าง sitemap.xml |
| Robots.txt | มีและถูกต้อง | สร้าง robots.txt |
| Open Graph | มี OG tags สำหรับ social sharing | เพิ่ม OG meta tags |
| Schema.org | มี structured data | เพิ่ม JSON-LD |
| Mobile responsive | ใช้งานได้บนมือถือ | ตรวจ viewport + responsive |
| Page speed | Load เร็ว | Optimize images, lazy load |
| HTTPS | ใช้ SSL | Vercel ให้ SSL ฟรี |

2. **สร้างหน้าเพจเพิ่มเติม** (ถ้าจำเป็น):
   - About page
   - Services/Products page
   - Testimonials page
   - Contact page
   - Blog (สำหรับ content marketing)

3. **ให้คะแนน SEO Score:**

| คะแนน | ระดับ | คำแนะนำ |
|---|---|---|
| 90-100 | Excellent | พร้อม launch |
| 70-89 | Good | แก้ minor issues แล้ว launch ได้ |
| 50-69 | Needs Work | ต้องแก้ก่อน launch |
| < 50 | Critical | ต้อง overhaul |

4. **สร้าง Action Plan** — รายการสิ่งที่ต้องแก้เรียงตาม priority

### Output: seo-report.md

```markdown
# SEO Audit Report: {project-name}

## Score: {X}/100

## Issues Found
### Critical (fix before launch)
- [ ] {issue}

### Important (fix within 1 week)
- [ ] {issue}

### Nice to Have
- [ ] {issue}

## Action Plan
1. {action}
2. {action}
```

### Tips
- ถ้ามี **geo skill** ติดตั้งอยู่แล้ว สามารถส่งต่อให้ `/geo audit` ทำ full GEO+SEO audit ได้
- **Schema.org** สำคัญมากสำหรับ AI search — ใช้ `/geo-schema` ถ้ามี
- อย่าลืม **OG image** สำหรับ social sharing — ใช้ภาพ 3D จากขั้น 2 ได้เลย

---

## Multi-Page Creation

เมื่อสร้างหน้าเพจเพิ่มเติม ต้องรักษา:

1. **Design consistency** — ใช้สี, ฟอนต์, layout เดียวกัน
2. **Navigation** — เชื่อมทุกหน้าผ่าน nav bar/menu
3. **Responsive** — ทุกหน้าต้องใช้งานได้บนมือถือ
4. **Animation style** — ใช้ scroll animation pattern เดียวกัน

### Page Template

```html
<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{Page Title} | {Brand Name}</title>
  <meta name="description" content="{page description}">
  <link rel="stylesheet" href="/styles/main.css">
</head>
<body>
  <!-- Shared Navigation -->
  <nav>...</nav>

  <!-- Page Content -->
  <main>
    <section class="scroll-section">...</section>
  </main>

  <!-- Shared Footer -->
  <footer>...</footer>

  <script src="/src/main.js"></script>
</body>
</html>
```

---

## Project State Tracking

บันทึกสถานะ pipeline ไว้ในไฟล์ `project-status.md`:

```markdown
# Project: {name}
## Status

| Step | Status | Notes |
|---|---|---|
| ① Brand Extract | ✅ Done / ⏳ In Progress / ❌ Not Started | |
| ② 3D Assets | ✅ / ⏳ / ❌ | |
| ③ Build Website | ✅ / ⏳ / ❌ | |
| ④ Deploy | ✅ / ⏳ / ❌ | URL: |
| ⑤ SEO Audit | ✅ / ⏳ / ❌ | Score: |

## Files
- Brand brief: `brand-brief.md`
- Asset prompts: `asset-prompts.md`
- Website: `~/Projects/{name}/`
- SEO report: `seo-report.md`
```

---

## Error Handling

| สถานการณ์ | วิธีแก้ |
|---|---|
| WebFetch ดึงเว็บไม่ได้ | ลองใช้ curl ผ่าน Bash, หรือขอให้ user copy HTML มาให้ |
| ไม่มี brand information | ถาม user โดยตรง: สี, ฟอนต์, logo |
| User ยังไม่มีภาพ 3D | ข้ามขั้น 2, ใช้ stock photos หรือ CSS animation แทน |
| gh CLI ไม่ได้ login | แนะนำ: `gh auth login` |
| Vercel deploy fail | ตรวจ build logs, แก้ error, deploy ใหม่ |
| เว็บไม่ responsive | ตรวจ viewport meta, ใช้ CSS Grid/Flexbox, ทดสอบใน DevTools |
| Animation กระตุก | ลด complexity, ใช้ `will-change`, optimize video size |
| SEO score ต่ำ | ทำตาม action plan ทีละข้อ, re-audit หลังแก้ |

---

## Integration with Other Skills

| Skill | ใช้เมื่อ |
|---|---|
| `/geo audit` | ต้องการ full GEO+SEO audit แบบละเอียด |
| `/geo-schema` | ต้องการสร้าง Schema.org structured data |
| `/geo-content` | ต้องการวิเคราะห์ content quality (E-E-A-T) |
| `/market-landing` | ต้องการ CRO analysis สำหรับ landing page |
| `/market-seo` | ต้องการ SEO content audit แบบเจาะลึก |
| `/market-brand` | ต้องการสร้าง brand guidelines ละเอียด |

---

## Prerequisites

| เครื่องมือ | จำเป็น? | ติดตั้ง |
|---|---|---|
| Claude Code | ✅ ต้องมี | — |
| gh CLI | ✅ ต้องมี (ขั้น 4) | `brew install gh` |
| Vercel CLI | แนะนำ (ขั้น 4) | `npm i -g vercel` |
| Node.js | แนะนำ | `brew install node` |
| Nano Banana 2 | ต้องใช้นอก Claude (ขั้น 2) | เว็บไซต์ |
| Kling 3.0 | ต้องใช้นอก Claude (ขั้น 2) | เว็บไซต์ |
| Anti-Gravity | ทางเลือก (ขั้น 3) | แอป |
| Firecrawl MCP | ทางเลือก (ขั้น 1) | MCP config |


---

## Auto-Evolution Protocol (MANDATORY)

**This skill participates in the agency-wide self-learning system.**
**Follow `~/.claude/skills/_evolution/auto-learn.md` for the full protocol.**

### BEFORE starting work:
1. Read `~/.claude/skills/_evolution/memory.md` — apply Critical Rules
2. Read `~/.claude/skills/_evolution/patterns/what-works.md` — use proven patterns
3. Read `~/.claude/skills/_evolution/patterns/anti-patterns.md` — avoid known failures

### AFTER completing work:
1. Update `~/.claude/skills/_evolution/engagement-counter.md` — increment counter, log this engagement
2. If bugs/lessons/patterns discovered → append to appropriate file in `~/.claude/skills/_evolution/`
3. If counter hits 10-interval → auto-generate mini-retrospective
4. If counter hits 30-interval → propose self-improvement to user
