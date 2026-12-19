import Section from "./Section";

interface Item {
  q: string;
  a: string;
}

const items: Item[] = [
  {
    q: "GEO ต่างกับ SEO ปกติยังไง?",
    a: "SEO คือทำให้ Google หาเจอ — GEO (Generative Engine Optimization) คือทำให้ ChatGPT, Gemini, Perplexity หยิบแบรนด์คุณไป ‘อ้างอิง’ ในคำตอบ. คนค้นหาน้อยลง ใช้ AI ถามมากขึ้น ถ้า AI ไม่รู้จักคุณ = คุณหายไปจากตลาด.",
  },
  {
    q: "AI จริง ๆ พูดถึงแบรนด์เราเหรอ? พิสูจน์ได้ไหม?",
    a: "ได้ — เรา monitor citation จาก ChatGPT, Gemini, Perplexity ทุกสัปดาห์ มี dashboard ให้ดู share of voice เทียบคู่แข่ง. ใน Free Audit เราให้ baseline report ก่อนเริ่มงาน.",
  },
  {
    q: "ทำไมไม่ขายเป็น retainer รายเดือน?",
    a: "เพราะเราเชื่อว่า retainer แบบกินรายเดือนโดยไม่วัดผลทำให้เอเจนซี่ขี้เกียจ. เรา scope ให้จบใน 90 วัน มี deliverable ชัด ถ้าต่อสัญญาก็ต่อเพราะเห็นผลจริง ไม่ใช่เพราะ ‘ติดแล้วออกไม่ได้’.",
  },
  {
    q: "ต้องเข้าใจ tech ขนาดไหนถึงทำงานด้วยกันได้?",
    a: "ไม่ต้องเข้าใจเลย. เราออกแบบให้เจ้าของบริษัทที่ไม่มี CTO, ไม่มี dev in-house ใช้ได้. ทุก deliverable มี plain-language report + handoff doc ที่แม้ทีมคุณไม่เคยเห็นโค้ดก็ต่อได้.",
  },
  {
    q: "ถ้าผลไม่ออกตามที่คาดล่ะ?",
    a: "เรา scope target ร่วมกันก่อนเริ่ม (เช่น TTFB ต่ำกว่า X, citation เพิ่มกี่ %). ถ้าถึงสิ้น sprint ไม่ถึง 70% ของเป้า เราทำงานต่อให้ฟรีจนถึงเป้า — เรามั่นใจเพราะเรา dogfood ทุก method กับธุรกิจตัวเอง.",
  },
  {
    q: "ข้อมูลลูกค้าจะปลอดภัยแค่ไหน?",
    a: "Data ownership เป็นของคุณ 100%. เรา encrypt ทุกอย่าง, ไม่เก็บ credentials หลังจบงาน, ลูกค้าได้ repo + document ทั้งหมด. ไม่มี lock-in.",
  },
];

export default function FAQ() {
  return (
    <Section
      id="faq"
      eyebrow="FAQ"
      title="คำถามที่เจ้าของธุรกิจถามบ่อย"
      description="ไม่เจอคำตอบ? ส่งคำถามมาได้เลย — ตอบภายใน 24 ชม."
    >
      <div className="grid gap-3 max-w-[900px]">
        {items.map((item, i) => (
          <details
            key={item.q}
            className="group rounded-[14px] border border-[var(--color-border-default)] bg-[var(--color-bg-surface)] p-6 transition-colors hover:border-white/20 open:border-[var(--color-accent)]/60"
            open={i === 0}
          >
            <summary className="flex cursor-pointer list-none items-center justify-between gap-6 text-[16px] font-semibold text-white">
              <span className="flex items-center gap-4">
                <span
                  className="font-mono text-[11px] tracking-[0.16em] text-[var(--color-accent-soft)]"
                  style={{ fontFamily: "var(--font-mono)" }}
                >
                  {String(i + 1).padStart(2, "0")}
                </span>
                {item.q}
              </span>
              <span
                aria-hidden
                className="text-[var(--color-fg-muted)] transition-transform group-open:rotate-45"
                style={{ fontFamily: "var(--font-mono)" }}
              >
                +
              </span>
            </summary>
            <p className="mt-4 pl-[46px] text-[15px] leading-relaxed text-[var(--color-fg-secondary)]">
              {item.a}
            </p>
          </details>
        ))}
      </div>
    </Section>
  );
}
