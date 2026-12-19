import Section from "./Section";

interface CaseStudy {
  industry: string;
  headline: string;
  narrative: string;
  metrics: { label: string; value: string }[];
}

const cases: CaseStudy[] = [
  {
    industry: "Hospital Group · Bangkok",
    headline: "ถูก ChatGPT อ้างเป็น ‘โรงพยาบาลหลัก’ ในภูมิภาค",
    narrative:
      "เครือโรงพยาบาลใหญ่ที่มีปัญหา AI ไม่พูดถึง แม้จะ rank หน้า 1 บน Google. เราทำ GEO audit 35 จุด + schema 6 แบบ + เขียน EEAT content 12 บทความภายใน 30 วัน.",
    metrics: [
      { label: "AI Citations", value: "+340%" },
      { label: "SEO Score", value: "100" },
      { label: "Time to ship", value: "30d" },
    ],
  },
  {
    industry: "Nursing Home · Greater Bangkok",
    headline: "TTFB 2.3s → 96ms · Lead cost ลด 42%",
    narrative:
      "เจ้าของบอกว่า ‘จ่ายเอเจนซี่มา 2 ปีแต่ไม่มีผลวัดได้’. เรารื้อ infra (Cloudflare + cache), ทำ schema LocalBusiness + NursingHome, เขียน 8 บทความใหม่, ปรับ Google Ads ทั้ง account.",
    metrics: [
      { label: "TTFB", value: "96ms" },
      { label: "New articles", value: "8" },
      { label: "Alt text", value: "200 รูป" },
    ],
  },
  {
    industry: "Premium Wellness · Phuket",
    headline: "Schema แบบที่ Perplexity ยกไปใช้จริงทุก query",
    narrative:
      "Clinic ระดับพรีเมียมที่มีแบรนด์แข็ง แต่ AI ยังหา entity ไม่เจอ. เราสร้าง knowledge graph + llms.txt + FAQ schema — Perplexity ยกไปใช้ใน answer 78% ของ query ที่เจาะ.",
    metrics: [
      { label: "Perplexity citation", value: "78%" },
      { label: "Entity coverage", value: "100%" },
      { label: "Bilingual", value: "TH+EN" },
    ],
  },
];

export default function CaseStudies() {
  return (
    <Section
      id="cases"
      eyebrow="Case Studies"
      title="ผลลัพธ์จริงที่วัดได้ ไม่ใช่ report สวย ๆ"
      description="งานที่เราทำมาแล้ว — anonymized. ถ้าอยากเห็น raw data + ก่อน/หลัง ทักมาคุย."
    >
      <div className="grid gap-5 lg:grid-cols-3">
        {cases.map((c) => (
          <article
            key={c.headline}
            className="flex flex-col rounded-[var(--radius-card)] border border-[var(--color-border-default)] bg-[var(--color-bg-surface)] p-8 transition-colors hover:border-white/20"
          >
            <p
              className="font-mono text-[11px] tracking-[0.18em] text-[var(--color-fg-muted)]"
              style={{ fontFamily: "var(--font-mono)" }}
            >
              {c.industry.toUpperCase()}
            </p>
            <h3 className="mt-4 text-[20px] font-semibold leading-[1.25] text-white">
              {c.headline}
            </h3>
            <p className="mt-4 flex-1 text-[14px] leading-relaxed text-[var(--color-fg-secondary)]">
              {c.narrative}
            </p>
            <div className="mt-6 grid grid-cols-3 gap-px rounded-[10px] border border-[var(--color-border-default)] bg-[var(--color-border-default)] overflow-hidden">
              {c.metrics.map((m) => (
                <div key={m.label} className="bg-[var(--color-bg)] p-3 text-center">
                  <div className="text-[15px] font-semibold text-white">
                    {m.value}
                  </div>
                  <div
                    className="mt-1 font-mono text-[9px] tracking-[0.14em] text-[var(--color-fg-muted)]"
                    style={{ fontFamily: "var(--font-mono)" }}
                  >
                    {m.label.toUpperCase()}
                  </div>
                </div>
              ))}
            </div>
          </article>
        ))}
      </div>
    </Section>
  );
}
