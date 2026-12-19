import { Activity, FileText, FolderOpen, Gauge } from "lucide-react";
import Link from "next/link";
import type { ClientRecord } from "@/lib/clients";

function formatDate(value: string | null) {
  if (!value) return "No activity";
  return new Intl.DateTimeFormat("th-TH", {
    dateStyle: "medium",
    timeStyle: "short"
  }).format(new Date(value));
}

export function ClientTable({ clients }: { clients: ClientRecord[] }) {
  return (
    <section className="panel clients-panel" id="clients">
      <div className="section-head">
        <div>
          <p className="eyebrow">Client CRM</p>
          <h2>ลูกค้าและหลักฐานในเครื่อง</h2>
        </div>
        <span className="count-pill">{clients.length} clients</span>
      </div>

      <div className="client-list">
        {clients.map((client) => (
          <article className="client-row" key={client.path}>
            <div className="client-main">
              <div className="client-mark">
                <FolderOpen size={18} aria-hidden="true" />
              </div>
              <div>
                <h3>
                  <Link href={`/clients/${client.slug}`}>{client.name}</Link>
                </h3>
                <p>{client.path}</p>
              </div>
            </div>
            <div className="client-meta">
              <span>{client.vertical}</span>
              <span>{client.packageName}</span>
              <span>{client.status}</span>
            </div>
            <div className="client-stats">
              <div>
                <Gauge size={16} aria-hidden="true" />
                <strong>{client.latestScore ?? "--"}</strong>
                <small>GEO Score</small>
              </div>
              <div>
                <FileText size={16} aria-hidden="true" />
                <strong>{client.reportCount}</strong>
                <small>Files</small>
              </div>
              <div>
                <Activity size={16} aria-hidden="true" />
                <strong>{client.pdfCount}</strong>
                <small>PDF</small>
              </div>
            </div>
            <div>
              <p className="next-action">{client.nextAction}</p>
              <p className="last-touch">{formatDate(client.latestActivity)}</p>
            </div>
          </article>
        ))}
      </div>
    </section>
  );
}
