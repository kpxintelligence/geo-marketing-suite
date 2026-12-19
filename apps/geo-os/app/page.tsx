import Link from "next/link";
import { Bot, Library, Plus, TimerReset } from "lucide-react";
import { AppShell } from "@/components/AppShell";
import { ClientTable } from "@/components/ClientTable";
import { PipelineBoard } from "@/components/PipelineBoard";
import { ReportCenter } from "@/components/ReportCenter";
import { SkillLibrary } from "@/components/SkillLibrary";
import { TaskQueue } from "@/components/TaskQueue";
import { WorkflowRunner } from "@/components/WorkflowRunner";
import { getClients } from "@/lib/clients";
import { getReports } from "@/lib/reports";
import { getSkills } from "@/lib/skills";
import { getPendingTasks } from "@/lib/tasks";

export const dynamic = "force-dynamic";

function averageScore(scores: Array<number | null>) {
  const valid = scores.filter((score): score is number => typeof score === "number");
  if (!valid.length) return null;
  return Math.round(valid.reduce((sum, score) => sum + score, 0) / valid.length);
}

function isGeoSeoMarketingSkill(category: string) {
  return category === "GEO" || category === "SEO" || category === "Marketing";
}

export default async function Home() {
  const [clients, skills, reports, tasks] = await Promise.all([
    getClients(),
    getSkills(),
    getReports(),
    getPendingTasks()
  ]);

  const visibleSkills = skills.filter((skill) => isGeoSeoMarketingSkill(skill.category));
  const avgScore = averageScore(clients.map((client) => client.latestScore));
  const geoSkillCount = visibleSkills.filter((skill) => skill.category === "GEO").length;
  const activeClients = clients.filter((client) => client.status === "Active").length;

  return (
    <AppShell>
      <header className="page-header">
        <div>
          <p className="eyebrow">Local GEO Agency OS</p>
          <h1>Agency operations dashboard</h1>
          <p>
            รับลูกค้าใหม่, ดู pipeline, queue workflow ให้ Codex และตรวจไฟล์ส่งมอบจาก workspace เดียวกัน
          </p>
        </div>
        <div className="page-actions">
          <Link className="primary-link" href="/clients/new">
            <Plus size={16} aria-hidden="true" />
            New client
          </Link>
          <a className="secondary-link" href="#workflows">
            <Bot size={16} aria-hidden="true" />
            Queue workflow
          </a>
          <a className="secondary-link" href="#skills">
            <Library size={16} aria-hidden="true" />
            Browse skills
          </a>
        </div>
      </header>

      <section className="metrics-strip dense" aria-label="Workspace metrics">
        <article>
          <span>Active Clients</span>
          <strong>{activeClients}</strong>
          <p>{clients.length} folders tracked</p>
        </article>
        <article>
          <span>Avg GEO Score</span>
          <strong>{avgScore ?? "--"}</strong>
          <p>from readable audit files</p>
        </article>
        <article>
          <span>Skills</span>
          <strong>{visibleSkills.length}</strong>
          <p>{geoSkillCount} GEO engines</p>
        </article>
        <article>
          <span>Pending</span>
          <strong>{tasks.length}</strong>
          <p>Codex task queue</p>
        </article>
      </section>

      <div className="status-band">
        <TimerReset size={18} aria-hidden="true" />
        <p>Recommended flow: New Client {"->"} GEO Audit {"->"} Proposal {"->"} Delivery {"->"} Retainer Monitor.</p>
      </div>

      <PipelineBoard clients={clients} />

      <div className="layout-grid">
        <ClientTable clients={clients} />
        <TaskQueue tasks={tasks} />
      </div>

      <WorkflowRunner clients={clients} />

      <div className="layout-grid bottom-grid">
        <SkillLibrary skills={visibleSkills} />
        <ReportCenter reports={reports} />
      </div>
    </AppShell>
  );
}
