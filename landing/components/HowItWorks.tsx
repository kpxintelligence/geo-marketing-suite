import Section from "./Section";

interface Step {
  num: string;
  title: string;
  description: string;
}

const steps: Step[] = [
  {
    num: "01",
    title: "Discover",
    description:
      "เช็คเว็บของคุณด้วย GEO audit 35 จุด — ดูว่า AI มองเห็นอะไร หาย entity ไหน schema ไหนขาด",
  },
  {
    num: "02",
    title: "Architect",
    description:
      "ออกแบบ information architecture + llms.txt + schema blueprint ให้ LLM เข้าใจธุรกิจคุณใน 1 ครั้ง",
  },
  {
    num: "03",
    title: "Ship",
    description:
      "แก้โค้ด เขียนบทความ deploy schema ภายใน 2 สัปดาห์ — ทุกอย่าง version-controlled, deploy ซ้ำได้",
  },
  {
    num: "04",
    title: "Monitor",
    description:
      "ติดตามทุกสัปดาห์ว่า ChatGPT พูดถึงคุณแค่ไหน ปรับ schema + content ต่อตามข้อมูลจริง",
  },
];

export default function HowItWorks() {
  return (
    <Section
      id="how"
      eyebrow="Process"
      title="Predictable. Shippable. Measurable."
      description="4 สเต็ปที่ทำซ้ำได้ทุก project — ไม่มี ‘รอเอเจนซี่กลับมาตอบ’"
    >
      <ol className="grid gap-px overflow-hidden rounded-[var(--radius-card)] border border-[var(--color-border-default)] bg-[var(--color-border-default)] md:grid-cols-2 lg:grid-cols-4">
        {steps.map((s) => (
          <li key={s.num} className="bg-[var(--color-bg)] p-8">
            <span
              className="font-mono text-[13px] font-medium tracking-[0.18em] text-[var(--color-accent-soft)]"
              style={{ fontFamily: "var(--font-mono)" }}
            >
              {s.num}
            </span>
            <h3 className="mt-10 text-[22px] font-semibold text-white">
              {s.title}
            </h3>
            <p className="mt-3 text-[15px] leading-relaxed text-[var(--color-fg-secondary)]">
              {s.description}
            </p>
          </li>
        ))}
      </ol>
    </Section>
  );
}
