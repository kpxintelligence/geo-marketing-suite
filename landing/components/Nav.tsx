export default function Nav() {
  return (
    <nav className="relative z-20 mx-auto flex w-full max-w-[1440px] items-center justify-between px-8 py-6">
      <a
        href="/"
        className="font-mono text-[13px] font-medium uppercase tracking-[0.28em] text-white"
        style={{ fontFamily: "var(--font-mono)" }}
      >
        GEO<span className="text-accent-soft">.</span>Agency
      </a>

      <div className="hidden items-center gap-9 md:flex">
        <a href="#services" className="nav-link">บริการ</a>
        <a href="#how" className="nav-link">วิธีทำงาน</a>
        <a href="#cases" className="nav-link">ลูกค้า</a>
        <a href="#pricing" className="nav-link">ราคา</a>
      </div>

      <div className="flex items-center gap-4">
        <a href="#contact" className="nav-link hidden sm:inline">เข้าสู่ระบบ</a>
        <a
          href="#audit"
          className="rounded-[8px] border border-white/15 px-4 py-2 text-sm text-white transition hover:border-white/30 hover:bg-white/5"
        >
          Free Audit
        </a>
      </div>
    </nav>
  );
}
