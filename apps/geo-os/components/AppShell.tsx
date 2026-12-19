import Link from "next/link";
import { Bot, FolderKanban, Home, Library, Plus, ScrollText } from "lucide-react";

export function AppShell({ children }: { children: React.ReactNode }) {
  return (
    <main className="app-shell">
      <aside className="sidebar" aria-label="GEO OS navigation">
        <div className="brand-block">
          <span>GEO</span>
          <strong>OS</strong>
        </div>
        <nav>
          <Link href="/">
            <Home size={18} aria-hidden="true" />
            Dashboard
          </Link>
          <Link href="/clients">
            <FolderKanban size={18} aria-hidden="true" />
            Clients
          </Link>
          <Link href="/clients/new">
            <Plus size={18} aria-hidden="true" />
            New Client
          </Link>
          <Link href="/#workflows">
            <Bot size={18} aria-hidden="true" />
            Workflows
          </Link>
          <Link href="/#skills">
            <Library size={18} aria-hidden="true" />
            Skills
          </Link>
          <Link href="/#reports">
            <ScrollText size={18} aria-hidden="true" />
            Reports
          </Link>
        </nav>
      </aside>
      <section className="workspace">{children}</section>
    </main>
  );
}
