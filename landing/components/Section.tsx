interface SectionProps {
  id?: string;
  eyebrow: string;
  title: React.ReactNode;
  description?: string;
  children: React.ReactNode;
}

export default function Section({
  id,
  eyebrow,
  title,
  description,
  children,
}: SectionProps) {
  return (
    <section
      id={id}
      className="relative mx-auto w-full max-w-[1440px] px-6 py-32 sm:px-10"
    >
      <div className="flex items-center gap-2">
        <span className="text-[var(--color-accent-soft)] text-sm">◆</span>
        <span className="eyebrow">{eyebrow}</span>
      </div>

      <h2 className="mt-6 max-w-[900px] text-[clamp(2rem,1rem+3.5vw,3.75rem)] font-extrabold leading-[1.05] tracking-[-0.02em] text-white">
        {title}
      </h2>

      {description && (
        <p className="mt-6 max-w-[560px] text-[17px] leading-relaxed text-[var(--color-fg-secondary)]">
          {description}
        </p>
      )}

      <div className="mt-16">{children}</div>
    </section>
  );
}
