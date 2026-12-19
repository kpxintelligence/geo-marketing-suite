const groups: { heading: string; items: { label: string; href: string }[] }[] = [
  {
    heading: "Services",
    items: [
      { label: "GEO Audit", href: "#services" },
      { label: "Schema & Structured Data", href: "#services" },
      { label: "AI-First Content", href: "#services" },
      { label: "Citation Monitoring", href: "#services" },
    ],
  },
  {
    heading: "Company",
    items: [
      { label: "How We Work", href: "#how" },
      { label: "Case Studies", href: "#cases" },
      { label: "Pricing", href: "#pricing" },
      { label: "FAQ", href: "#faq" },
    ],
  },
  {
    heading: "Resources",
    items: [
      { label: "GEO Playbook (free)", href: "#" },
      { label: "Schema cheatsheet", href: "#" },
      { label: "Blog", href: "#" },
      { label: "llms.txt spec", href: "#" },
    ],
  },
  {
    heading: "Contact",
    items: [
      { label: "hello@geo.agency", href: "mailto:hello@geo.agency" },
      { label: "LINE @geoagency", href: "#" },
      { label: "Book a call", href: "#contact" },
    ],
  },
];

export default function Footer() {
  return (
    <footer className="relative border-t border-[var(--color-border-default)] bg-[var(--color-bg)]">
      <div className="mx-auto w-full max-w-[1440px] px-6 py-20 sm:px-10">
        <div className="grid gap-10 lg:grid-cols-[1.3fr_2fr]">
          <div>
            <a
              href="/"
              className="font-mono text-[14px] font-medium uppercase tracking-[0.28em] text-white"
              style={{ fontFamily: "var(--font-mono)" }}
            >
              GEO<span className="text-[var(--color-accent-soft)]">.</span>Agency
            </a>
            <p className="mt-6 max-w-[360px] text-[14px] leading-relaxed text-[var(--color-fg-secondary)]">
              Generative Engine Optimization สำหรับธุรกิจไทย. เขียน schema, สร้าง content ที่ AI citation, วัดผลจริง ทุกสัปดาห์.
            </p>
            <p
              className="mt-6 font-mono text-[11px] tracking-[0.16em] text-[var(--color-fg-muted)]"
              style={{ fontFamily: "var(--font-mono)" }}
            >
              BANGKOK · BUILT FOR AI SEARCH ERA
            </p>
          </div>

          <nav className="grid grid-cols-2 gap-8 sm:grid-cols-4">
            {groups.map((g) => (
              <div key={g.heading}>
                <h4
                  className="font-mono text-[11px] font-medium uppercase tracking-[0.18em] text-white"
                  style={{ fontFamily: "var(--font-mono)" }}
                >
                  {g.heading}
                </h4>
                <ul className="mt-5 space-y-3">
                  {g.items.map((item) => (
                    <li key={item.label}>
                      <a
                        href={item.href}
                        className="text-[13px] text-[var(--color-fg-secondary)] transition-colors hover:text-white"
                      >
                        {item.label}
                      </a>
                    </li>
                  ))}
                </ul>
              </div>
            ))}
          </nav>
        </div>

        <div className="mt-16 flex flex-col items-start justify-between gap-4 border-t border-[var(--color-border-default)] pt-8 sm:flex-row sm:items-center">
          <p
            className="font-mono text-[11px] tracking-[0.16em] text-[var(--color-fg-muted)]"
            style={{ fontFamily: "var(--font-mono)" }}
          >
            © 2026 GEO.AGENCY — ALL RIGHTS RESERVED
          </p>
          <div className="flex gap-6">
            <a
              href="#"
              className="font-mono text-[11px] tracking-[0.16em] text-[var(--color-fg-muted)] hover:text-white"
              style={{ fontFamily: "var(--font-mono)" }}
            >
              PRIVACY
            </a>
            <a
              href="#"
              className="font-mono text-[11px] tracking-[0.16em] text-[var(--color-fg-muted)] hover:text-white"
              style={{ fontFamily: "var(--font-mono)" }}
            >
              TERMS
            </a>
            <a
              href="#"
              className="font-mono text-[11px] tracking-[0.16em] text-[var(--color-fg-muted)] hover:text-white"
              style={{ fontFamily: "var(--font-mono)" }}
            >
              LLMS.TXT
            </a>
          </div>
        </div>
      </div>
    </footer>
  );
}
