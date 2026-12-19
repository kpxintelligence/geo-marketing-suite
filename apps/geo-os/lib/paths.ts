import os from "node:os";
import path from "node:path";

export const workspaceRoot =
  process.env.GEO_WORKSPACE_ROOT ?? path.resolve(process.cwd(), "../..");

export const clientsRoot = path.join(workspaceRoot, "clients");
export const tasksRoot = path.join(workspaceRoot, "tasks");
export const pendingTasksRoot = path.join(tasksRoot, "pending");
export const completedTasksRoot = path.join(tasksRoot, "completed");
export const skillsRoot =
  process.env.GEO_SKILLS_ROOT ?? path.join(os.homedir(), ".codex", "skills");

export function relativeToWorkspace(filePath: string) {
  return path.relative(workspaceRoot, filePath);
}
