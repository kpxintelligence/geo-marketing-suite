## Steps

### Step 1: โหลด Context ลูกค้า
```
1.1 อ่าน clients/[ชื่อ]/profile.md → บริการ, กลุ่มเป้าหมาย, ภาษา
1.2 อ่าน clients/[ชื่อ]/GEO-AUDIT-REPORT.md → content gaps ที่ระบุไว้
1.3 ดู citation-history.json → หัวข้อไหนเคย cite แล้ว
1.4 ระบุ Content Gaps ที่ยังไม่มี
```

### Step 2: เลือก Content Types ที่ AI ชอบ Cite

| Priority | Type | Format | AI Citation Rate |
|----------|------|--------|-----------------|
| สูงสุด | FAQ | Q&A 5-10 ข้อ | 3.2x ปกติ |
| สูงสุด | How-to | Step-by-step | 2.8x |
| สูง | Comparison | [A] vs [B] | 2.5x |
| สูง | Expert Answer | Quote + Data | 2.4x |
| กลาง | Listicle | "5 สิ่งที่ต้องรู้" | 1.8x |
| กลาง | Local Guide | "คู่มือ [บริการ] ใน [เมือง]" | 1.6x |
| กลาง | Case Study | Before/After | 1.4x |

### Step 3: สร้าง Content Calendar

```markdown
# Content Calendar: [ชื่อลูกค้า]