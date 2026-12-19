import Section from "./Section";

interface Plan {
  kicker: string;
  name: string;
  price: string;
  priceNote?: string;
  description: string;
  features: string[];
  ctaLabel: string;
  highlight?: boolean;
}

const plans: Plan[] = [
  {
    kicker: "Starter",
    name: "Free Audit",
    price: "฿0",
    priceNote: "ครั้งเดียว · ไม่ผูกมัด",
    description:
      "สแกนเว็บคุณ 35 จุดให้ฟรี — รายงาน 15 หน้า + แผน 90 วันไว้เลือกจะทำเองหรือให้เราทำ.",
    features: [
      "GEO scan 35 checkpoints",
      "Schema gap report",
      "Citation baseline (ChatGPT/Gemini/Perplexity)",
      "Top 10 quick wins",
    ],
    ctaLabel: "รับ Audit ฟรี",
  },
  {
    kicker: "Most Popular",
    name: "Sprint",
    price: "฿89,000",
    priceNote: "/ 90-day project · จบในโปรเจ็ค ไม่กินรายเดือน",
    description:
      "สำหรับธุรกิจที่เบื่อจ่ายเอเจนซี่เดือนชนเดือน. เราลุยให้ครบภายใน 90 วัน — audit, schema, content, deploy.",
    features: [
      "ทุกอย่างใน Free Audit",
      "Schema deployment ครบระบบ",
      "12 บทความ EEAT (TH+EN)",
      "Performance tuning (target TTFB < 200ms)",
      "Citation monitoring 90 วัน",
      "Weekly sync call",
    ],
    ctaLabel: "เริ่ม Sprint",
    highlight: true,
  },
  {
    kicker: "Enterprise",
    name: "Custom",
    price: "คุยกัน",
    description:
      "สำหรับเครือโรงพยาบาล, แบรนด์ระดับประเทศ, multi-site. Scope + timeline + SLA กำหนดร่วมกัน.",
    features: [
      "Multi-site GEO architecture",
      "Dedicated knowledge graph",
      "Custom LLM fine-tuning",
      "On-premise deploy option",
      "SLA + dedicated team",
      "Quarterly board-ready report",
    ],
    ctaLabel: "คุยกับทีม",
  },
];

export default function Pricing() {
  return (
    <Section
      id="pricing"
      eyebrow="Pricing"
      title="ราคาโปร่งใส ไม่มี retainer ซ่อน"
      description="จ่ายเท่าที่เห็นผล — ไม่มีกินค่าหัวคิวรายเดือนโดยไม่สร้าง value."
    >
      <div className="grid gap-5 lg:grid-cols-3">
        {plans.map((p) => (
          <PlanCard key={p.name} plan={p} />
        ))}
      </div>

      <p
        className="mt-10 text-center font-mono text-[12px] tracking-[0.16em] text-[var(--color-fg-muted)]"
        style={{ fontFamily: "var(--font-mono)" }}
      >
        ทุก plan รวม · TRANSPARENT REPORTING · NO LOCK-IN · DATA OWNERSHIP 100% ของคุณ
      </p>
    </Section>
  );
}

function PlanCard({ plan }: { plan: Plan }) {
  const isHighlight = plan.highlight;
  return (
    <article
      className="relative flex flex-col rounded-[var(--radius-card)] border p-8"
      style={{
        background: "var(--color-bg-surface)",
        borderColor: isHighlight
          ? "var(--color-accent)"
          : "var(--color-border-default)",
        boxShadow: isHighlight
          ? "0 0 0 1px rgba(99,102,241,0.25), 0 20px 60px -20px rgba(99,102,241,0.45)"
          : "none",
      }}
    >
      {isHighlight && <span className="chip mb-6 !text-[10px]">Most Popular</span>}
      {!isHighlight && (
        <p
          className="mb-6 font-mono text-[11px] tracking-[0.18em] text-[var(--color-fg-muted)]"
          style={{ fontFamily: "var(--font-mono)" }}
        >
          {plan.kicker.toUpperCase()}
        </p>
      )}

      <h3 className="text-[28px] font-extrabold tracking-[-0.015em] text-white">
        {plan.name}
      </h3>

      <div className="mt-5 flex items-baseline gap-2">
        <span className="text-[40px] font-extrabold leading-none text-white">
          {plan.price}
        </span>
        {plan.priceNote && (
          <span className="text-sm text-[var(--color-fg-muted)]">
            {plan.priceNote}
          </span>
        )}
      </div>

      <p className="mt-5 text-[14px] leading-relaxed text-[var(--color-fg-secondary)]">
        {plan.description}
      </p>

      <ul className="mt-6 flex-1 space-y-3 text-[14px] text-[var(--color-fg-secondary)]">
        {plan.features.map((f) => (
          <li key={f} className="flex items-start gap-3">
            <span className="mt-[2px] text-[var(--color-accent-soft)]">✓</span>
            <span>{f}</span>
          </li>
        ))}
      </ul>

      <a
        href="#contact"
        className={`btn mt-8 w-full justify-center ${
          isHighlight ? "btn-primary" : "btn-ghost"
        }`}
      >
        {plan.ctaLabel}
      </a>
    </article>
  );
}
