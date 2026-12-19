---
name: flowaccount-api
description: >
  FlowAccount API — ลงบัญชีจริงผ่าน API สร้างใบแจ้งหนี้ ใบกำกับภาษี ใบเสร็จ
  จัดการลูกค้า สินค้า รับชำระเงิน ดูรายงาน
  ใช้เมื่อผู้ใช้พิมพ์: api, ออกบิล, สร้างใบแจ้งหนี้, สร้างใบกำกับภาษี,
  สร้างใบเสร็จ, สร้างใบเสนอราคา, รับชำระ, ลงบัญชี, เปิดบิล, invoice
---

# FlowAccount API — ลงบัญชีจริงผ่าน API

> สร้างเอกสารทางบัญชีจริง จัดการลูกค้า สินค้า รับชำระเงิน ผ่าน FlowAccount OpenAPI

---

## Quick Reference

| Command | ใช้เมื่อ |
|---------|---------|
| `/flowaccount-api health` | ตรวจการเชื่อมต่อ API |
| `/flowaccount-api contacts` | จัดการลูกค้า/ผู้จำหน่าย |
| `/flowaccount-api invoice` | สร้างใบแจ้งหนี้ |
| `/flowaccount-api tax-invoice` | สร้างใบกำกับภาษี |
| `/flowaccount-api receipt` | สร้างใบเสร็จรับเงิน |
| `/flowaccount-api quotation` | สร้างใบเสนอราคา |
| `/flowaccount-api cash-invoice` | สร้างใบกำกับภาษี/ใบเสร็จ (เงินสด) |
| `/flowaccount-api products` | จัดการสินค้า/บริการ |
| `/flowaccount-api pay` | บันทึกรับชำระเงิน |
| `/flowaccount-api report` | ดูรายงาน (รายได้, ค้างชำระ, เกินกำหนด) |

---

## Prerequisites

```bash
# ตั้งค่า API Key ใน .env
cat > ~/.claude/skills/.env << 'EOF'
FLOWACCOUNT_API_KEY=your-api-key-here
FLOWACCOUNT_COMPANY_ID=your-company-id
FLOWACCOUNT_ENV=production
EOF
```

> ต้องใช้ FlowAccount **Pro** หรือ **Business** plan

---

## API Script

```
~/.claude/skills/flowaccount-advanced/scripts/flowaccount-api.py
```

## Workflow

เมื่อ user สั่งให้ลงบัญชี:

```
1. ตรวจ API connection → python3 scripts/flowaccount-api.py health
2. ถ้ายังไม่มี contact → สร้างลูกค้า
3. เลือกประเภทเอกสาร:
   - ขายเงินสด → cash-invoices
   - ส่งใบแจ้งหนี้ก่อน → billing-notes
   - เสนอราคาก่อน → quotations
4. กรอกรายการสินค้า/บริการ
5. ตรวจสอบ VAT type (รวม/ไม่รวม/ยกเว้น)
6. ยืนยันกับ user ก่อนสร้าง
7. สร้างเอกสาร → แสดงเลขที่ + ยอดรวม
8. ถามว่าจะบันทึกรับชำระเลยหรือไม่
```

## CLI Examples

### ตรวจสอบการเชื่อมต่อ
```bash
python3 ~/.claude/skills/flowaccount-advanced/scripts/flowaccount-api.py health
```

### จัดการลูกค้า
```bash
# ดูรายชื่อ
python3 scripts/flowaccount-api.py contacts list

# สร้างลูกค้าใหม่
python3 scripts/flowaccount-api.py contacts create \
  --name "ABC Co.,Ltd." --tax-id "0105565012345" --email "info@abc.com"
```

### สร้างเอกสาร
```bash
# ใบแจ้งหนี้
python3 scripts/flowaccount-api.py billing-notes create \
  --contact-id 12345 \
  --items '[{"name":"บริการที่ปรึกษา","price":15000}]' \
  --due-days 30

# ใบกำกับภาษี
python3 scripts/flowaccount-api.py tax-invoices create \
  --contact-id 12345 \
  --items '[{"name":"ค่าบริการ","price":50000}]'

# ใบเสนอราคา
python3 scripts/flowaccount-api.py quotations create \
  --contact-id 12345 \
  --items '[{"name":"Retainer 3 เดือน","price":25000,"quantity":3}]'
```

### รับชำระเงิน
```bash
python3 scripts/flowaccount-api.py billing-notes pay 67890 \
  --amount 53500 --method transfer --date 2026-03-25
```

### รายงาน
```bash
python3 scripts/flowaccount-api.py report revenue --month 3 --year 2026
python3 scripts/flowaccount-api.py report outstanding
python3 scripts/flowaccount-api.py report overdue
```

---

## VAT Types

| รหัส | ประเภท | ใช้เมื่อ |
|------|--------|---------|
| 1 | ราคารวม VAT | ขายปกติ (107 = สินค้า 100 + VAT 7) |
| 2 | ราคาไม่รวม VAT | ราคาก่อน VAT (100 + VAT 7 = 107) |
| 3 | ยกเว้น VAT | สินค้าเกษตร, ยา, หนังสือ |
| 4 | VAT 0% | ส่งออก, บริการในต่างประเทศ |

## Document Status Flow

```
ฉบับร่าง (1) → เปิด (2) → ส่งแล้ว (3) → ชำระบางส่วน (5) → ชำระแล้ว (6)
     ↓              ↓            ↓              ↓
                         ยกเลิก (9) — ได้จากทุกสถานะยกเว้น "ชำระแล้ว"
```

---

## Error Handling

| สถานการณ์ | Action |
|----------|--------|
| API Key ไม่ถูกต้อง | แนะนำตรวจสอบ .env และ FlowAccount plan |
| Contact ไม่พบ | แนะนำสร้างใหม่ด้วย contacts create |
| ยอดเงินไม่ตรง | แสดง preview ให้ยืนยันก่อนสร้าง |
| Network error | แนะนำ retry หรือตรวจสอบ internet |


---

## Auto-Evolution Protocol

ก่อนเริ่มทำงาน ให้อ่าน `~/.claude/skills/_evolution/auto-learn.md` แล้วทำตาม BEFORE/AFTER protocol
