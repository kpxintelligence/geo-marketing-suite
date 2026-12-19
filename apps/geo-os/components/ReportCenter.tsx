import { FileArchive, FileCode2, FileText } from "lucide-react";
import type { ReportRecord } from "@/lib/reports";

function IconForType({ type }: { type: string }) {
  if (type === "PDF" || type === "PPTX") return <FileArchive size={16} aria-hidden="true" />;
  if (type === "JSON" || type === "HTML") return <FileCode2 size={16} aria-hidden="true" />;
  return <FileText size={16} aria-hidden="true" />;
}

export function ReportCenter({ reports }: { reports: ReportRecord[] }) {
  return (
    <section className="panel reports-panel" id="reports">
      <div className="section-head">
        <div>
          <p className="eyebrow">Report Center</p>
          <h2>รายงานล่าสุด</h2>
        </div>
        <span className="count-pill">{reports.length} files</span>
      </div>

      <div className="report-list">
        {reports.slice(0, 18).map((report) => (
          <article className="report-row" key={`${report.client}-${report.path}`}>
            <div className="file-chip">
              <IconForType type={report.type} />
              {report.type}
            </div>
            <div>
              <h3>{report.name}</h3>
              <p>{report.client} · {report.path}</p>
            </div>
            <span>{report.sizeKb} KB</span>
          </article>
        ))}
      </div>
    </section>
  );
}
