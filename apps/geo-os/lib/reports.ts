import fs from "node:fs/promises";
import path from "node:path";
import { clientsRoot, relativeToWorkspace } from "./paths";
import { listDirectories } from "./fs-safe";

export type ReportRecord = {
  client: string;
  name: string;
  type: string;
  path: string;
  updatedAt: string;
  sizeKb: number;
};

const reportExtensions = new Set([".md", ".pdf", ".pptx", ".json", ".html"]);

export async function getReports(): Promise<ReportRecord[]> {
  const clientNames = await listDirectories(clientsRoot);
  const reports: ReportRecord[] = [];

  for (const client of clientNames) {
    const clientPath = path.join(clientsRoot, client);
    const entries = await fs.readdir(clientPath, { withFileTypes: true }).catch(() => []);

    for (const entry of entries) {
      if (!entry.isFile()) continue;
      const extension = path.extname(entry.name).toLowerCase();
      if (!reportExtensions.has(extension)) continue;
      const fullPath = path.join(clientPath, entry.name);
      const stat = await fs.stat(fullPath).catch(() => null);
      if (!stat) continue;

      reports.push({
        client,
        name: entry.name,
        type: extension.replace(".", "").toUpperCase(),
        path: relativeToWorkspace(fullPath),
        updatedAt: stat.mtime.toISOString(),
        sizeKb: Math.max(1, Math.round(stat.size / 1024))
      });
    }
  }

  return reports.sort((a, b) => Date.parse(b.updatedAt) - Date.parse(a.updatedAt));
}
