export default function Hero() {
  return (
    <section className="relative isolate overflow-hidden">
      <div className="bg-dots absolute inset-0 -z-10" aria-hidden />

      <div className="mx-auto flex min-h-[90vh] max-w-[1440px] flex-col items-center justify-center px-6 pb-24 pt-16 text-center">
        <span className="chip">
          <span className="text-accent-soft">◆</span>
          Generative Engine Optimization
        </span>

        <h1 className="headline mt-10 max-w-[1000px]">
          <span className="block text-white">Rank. Cite.</span>
          <span className="headline-accent block">Get found by AI.</span>
        </h1>

        <p className="mt-8 max-w-[620px] text-[17px] leading-relaxed text-[var(--color-fg-secondary)]">
          เราช่วยให้ธุรกิจของคุณถูกค้นพบโดย ChatGPT, Gemini และ Perplexity
          ไม่ใช่แค่ Google — พร้อม SEO 100/100, TTFB ต่ำกว่า 100ms,
          และ schema ที่ AI เข้าใจจริง.
        </p>

        <div className="mt-10 flex flex-wrap items-center justify-center gap-4">
          <a href="#audit" className="btn btn-primary">
            รับ Audit ฟรี <ArrowRight />
          </a>
          <a href="#how" className="btn btn-ghost">
            ดูวิธีทำงาน
          </a>
        </div>

        <div className="stat-row mt-16">
          <div className="stat-cell">
            <div className="stat-value">96%</div>
            <div className="stat-label">Faster TTFB</div>
          </div>
          <div className="stat-cell">
            <div className="stat-value">100</div>
            <div className="stat-label">SEO Score</div>
          </div>
          <div className="stat-cell">
            <div className="stat-value">5 วัน</div>
            <div className="stat-label">Deploy time</div>
          </div>
        </div>

        <div className="mt-24 flex flex-col items-center gap-3 text-[var(--color-fg-muted)]">
          <span className="eyebrow">Scroll</span>
          <span className="scroll-cue" aria-hidden />
        </div>
      </div>
    </section>
  );
}

function ArrowRight() {
  return (
    <svg
      width="16"
      height="16"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="2.2"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden
    >
      <line x1="5" y1="12" x2="19" y2="12" />
      <polyline points="12 5 19 12 12 19" />
    </svg>
  );
}
