## Common Issues & Solutions

| Issue | Cause | Solution |
|-------|-------|----------|
| กดสร้าง Mini App Channel ไม่ได้ | ยังไม่ได้ขอสิทธิ์ | ส่งอีเมลไป dl_api_th@linecorp.com (ตรวจสอบอีเมลล่าสุดที่ LINE Developer Docs ก่อนส่ง) พร้อม Developer ID |
| ชื่อ Channel error | ใช้คำว่า "LINE" ในชื่อ | เปลี่ยนชื่อไม่ให้มีคำว่า LINE |
| เปิด URL จาก StackBlitz ไม่ได้ | ยังไม่ได้ Sign In | Sign In StackBlitz ด้วย GitHub/Google |
| เปิดบน Desktop แล้วค่าไม่ขึ้น | ยังไม่ได้ Login LIFF | เพิ่มปุ่ม Login + เขียน liff.login() |
| ปุ่ม Send Message ไม่แสดงบน Desktop | ปกติ — ใช้ได้เฉพาะใน LINE App | เช็ค liff.isInClient() แล้วแสดงปุ่มเฉพาะใน App |
| ดึงอีเมลไม่ได้ | ยังไม่ได้เปิด scope email | เปิด OpenID Connect + เพิ่ม scope openid, email |
| Consent ขึ้นใหม่ | เพิ่ม scope ใหม่ | ปกติ — ลูกค้าต้อง consent ทุกครั้งที่เพิ่ม scope |
| Mini App ไม่ link กับ LINE OA | คนละ Provider | ต้องอยู่ Provider เดียวกัน (ย้าย Channel ข้าม Provider ไม่ได้) |
| Shortcut ไม่ทำงานบน Desktop | ฟีเจอร์สำหรับมือถือเท่านั้น | ทดสอบบนมือถือ |
| Shortcut ไม่ทำงานใน Production | ต้องเป็น Verified Mini App | ยื่นขอ Verify กับ LINE |

---
