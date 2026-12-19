import fs from "node:fs/promises";
import path from "node:path";
import { pendingTasksRoot, relativeToWorkspace } from "./paths";

export type PendingTask = {
  name: string;
  path: string;
  updatedAt: string;
};

function slugify(value: string) {
  return value
    .toLowerCase()
    .normalize("NFKD")
    .replace(/[^\p{Letter}\p{Number}\s-]/gu, "")
    .trim()
    .replace(/\s+/g, "-")
    .slice(0, 80);
}

export async function createCodexTask(formData: FormData) {
  "use server";

  const workflow = String(formData.get("workflow") ?? "custom-task");
  const client = String(formData.get("client") ?? "No client selected");
  const url = String(formData.get("url") ?? "").trim();
  const skill = String(formData.get("skill") ?? "").trim();
  const notes = String(formData.get("notes") ?? "").trim();
  const now = new Date();
  const id = `${now.toISOString().slice(0, 10)}-${slugify(workflow)}-${slugify(client || "general")}`;
  const filePath = path.join(pendingTasksRoot, `${id}.md`);

  await fs.mkdir(pendingTasksRoot, { recursive: true });
  await fs.writeFile(
    filePath,
    `# Codex Task: ${workflow}

Timestamp: ${now.toISOString()}
Version: 1.0
Client: ${client}
URL: ${url || "N/A"}
Preferred skill: ${skill || "Let Codex choose"}

## Goal
Run the selected GEO Agency workflow using the local workspace as source of truth.

## Instructions
- Read AGENTS.md, goals.md, company.md, glossary.md, MASTER_PLAYBOOK.md, and SKILLS_GUIDE.md when relevant.
- If a client is selected, read clients/${client}/profile.md if it exists, then inspect the client's existing files.
- Produce Thai + English client deliverables when the output is client-facing.
- Include scores from 0-100 where the workflow is an audit, report, or assessment.
- Every recommendation must include Priority: High/Medium/Low and Effort: ต่ำ/กลาง/สูง.
- End with a practical 30-day action plan where applicable.
- Respect client privacy and do not mix client-specific data across accounts.

## Requested Work
${notes || "No extra notes provided."}

## Suggested Command
\`\`\`text
/${skill || workflow} ${client !== "No client selected" ? client : url}
\`\`\`
`,
    "utf8"
  );
}

export async function getPendingTasks(): Promise<PendingTask[]> {
  const entries = await fs.readdir(pendingTasksRoot, { withFileTypes: true }).catch(() => []);
  const tasks = await Promise.all(
    entries
      .filter((entry) => entry.isFile() && entry.name.endsWith(".md"))
      .map(async (entry) => {
        const fullPath = path.join(pendingTasksRoot, entry.name);
        const stat = await fs.stat(fullPath);
        return {
          name: entry.name,
          path: relativeToWorkspace(fullPath),
          updatedAt: stat.mtime.toISOString()
        };
      })
  );

  return tasks.sort((a, b) => Date.parse(b.updatedAt) - Date.parse(a.updatedAt));
}
