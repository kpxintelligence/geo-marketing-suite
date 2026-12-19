import Link from "next/link";
import type { ClientRecord } from "@/lib/clients";

const stages = [
  { name: "Prospect", match: (client: ClientRecord) => client.status === "Prospect" || client.nextAction.includes("onboarding") },
  { name: "Audit", match: (client: ClientRecord) => client.nextAction.includes("audit") },
  { name: "Proposal", match: (client: ClientRecord) => client.nextAction.includes("proposal") },
  { name: "Delivery", match: (client: ClientRecord) => client.nextAction.includes("report") },
  { name: "Retainer", match: (client: ClientRecord) => client.nextAction.includes("monitoring") || client.packageName.includes("Retainer") }
];

export function PipelineBoard({ clients }: { clients: ClientRecord[] }) {
  return (
    <section className="panel pipeline-panel">
      <div className="section-head compact">
        <div>
          <p className="eyebrow">Pipeline</p>
          <h2>สถานะงานลูกค้า</h2>
        </div>
      </div>
      <div className="pipeline-grid">
        {stages.map((stage) => {
          const stageClients = clients.filter(stage.match);
          return (
            <div className="stage-column" key={stage.name}>
              <div className="stage-head">
                <strong>{stage.name}</strong>
                <span>{stageClients.length}</span>
              </div>
              {stageClients.length === 0 ? (
                <p className="stage-empty">No clients</p>
              ) : (
                stageClients.map((client) => (
                  <Link className="stage-card" href={`/clients/${client.slug}`} key={client.path}>
                    <strong>{client.name}</strong>
                    <span>{client.nextAction}</span>
                  </Link>
                ))
              )}
            </div>
          );
        })}
      </div>
    </section>
  );
}
