import { Bot, FilePlus2, Play, RadioTower, ScrollText, ShieldCheck, WandSparkles } from "lucide-react";
import { createCodexTask } from "@/lib/tasks";
import type { ClientRecord } from "@/lib/clients";

const workflows = [
  { label: "รับลูกค้าใหม่", value: "new-client", skill: "new-client", icon: FilePlus2 },
  { label: "GEO Quick", value: "geo-quick", skill: "geo-quick", icon: Play },
  { label: "Full GEO Audit", value: "geo-audit", skill: "geo-audit", icon: ShieldCheck },
  { label: "Schema Setup", value: "geo-schema", skill: "geo-schema", icon: WandSparkles },
  { label: "Proposal", value: "proposal-gen", skill: "proposal-gen", icon: ScrollText },
  { label: "Audit Delivery", value: "audit-delivery", skill: "audit-delivery", icon: Bot },
  { label: "Monthly Monitor", value: "geo-monitor", skill: "geo-monitor", icon: RadioTower }
];

export function WorkflowRunner({ clients }: { clients: ClientRecord[] }) {
  return (
    <section className="panel workflow-panel" id="workflows">
      <div className="section-head">
        <div>
          <p className="eyebrow">Workflow Runner</p>
          <h2>สร้างงานให้ Codex ทำต่อ</h2>
        </div>
      </div>

      <div className="workflow-grid">
        {workflows.map((workflow) => {
          const Icon = workflow.icon;
          return (
            <form action={createCodexTask} className="workflow-card" key={workflow.value}>
              <input name="workflow" type="hidden" value={workflow.value} />
              <input name="skill" type="hidden" value={workflow.skill} />
              <div className="workflow-icon">
                <Icon size={19} aria-hidden="true" />
              </div>
              <div>
                <h3>{workflow.label}</h3>
                <p>/{workflow.skill}</p>
              </div>
              <label>
                <span>Client</span>
                <select name="client" defaultValue={clients[0]?.name ?? ""}>
                  {clients.map((client) => (
                    <option key={client.path} value={client.name}>
                      {client.name}
                    </option>
                  ))}
                </select>
              </label>
              <label>
                <span>URL / Context</span>
                <input name="url" placeholder="https://example.com" />
              </label>
              <label>
                <span>Notes</span>
                <textarea name="notes" placeholder="สิ่งที่อยากให้ Codex โฟกัส" rows={3} />
              </label>
              <button type="submit">
                <Play size={15} aria-hidden="true" />
                Queue task
              </button>
            </form>
          );
        })}
      </div>
    </section>
  );
}
