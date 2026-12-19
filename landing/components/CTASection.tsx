export default function CTASection() {
  return (
    <section
      id="contact"
      className="relative mx-auto w-full max-w-[1440px] px-6 py-32 sm:px-10"
    >
      <div
        className="relative overflow-hidden rounded-[24px] border border-[var(--color-accent)]/40 p-12 text-center sm:p-20"
        style={{
          background:
            "radial-gradient(ellipse 70% 100% at 50% 0%, rgba(99,102,241,0.25), transparent 60%), var(--color-bg-surface)",
        }}
      >
        <div className="bg-dots absolute inset-0 -z-10 opacity-40" aria-hidden />

        <div className="flex items-center justify-center gap-2">
          <span className="text-[var(--color-accent-soft)]">◆</span>
          <span className="eyebrow">Ready to be cited?</span>
        </div>

        <h2 className="mx-auto mt-6 max-w-[900px] text-[clamp(2rem,1rem+3.8vw,4rem)] font-extrabold leading-[1.05] tracking-[-0.025em] text-white">
          หยุดจ่ายเอเจนซี่รายเดือน <br className="hidden sm:block" />
          <span className="text-[var(--color-accent-soft)]">เริ่มวัดผลที่ AI มองเห็น.</span>
        </h2>

        <p className="mx-auto mt-6 max-w-[580px] text-[17px] leading-relaxed text-[var(--color-fg-secondary)]">
          รับ Audit ฟรี 15 หน้า ภายใน 72 ชม. — ไม่ต้องใส่บัตร ไม่ผูกมัด.
        </p>

        <div className="mt-10 flex flex-wrap items-center justify-center gap-4">
          <a href="#audit" className="btn btn-primary">
            รับ Audit ฟรี →
          </a>
          <a href="mailto:hello@geo.agency" className="btn btn-ghost">
            คุยกับทีม
          </a>
        </div>

        <p
          className="mt-10 font-mono text-[11px] tracking-[0.18em] text-[var(--color-fg-muted)]"
          style={{ fontFamily: "var(--font-mono)" }}
        >
          RESPONSE TIME &lt; 24H · NO CC REQUIRED · NO LOCK-IN
        </p>
      </div>
    </section>
  );
}
