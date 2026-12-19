import fs from "node:fs/promises";
import path from "node:path";
import { redirect } from "next/navigation";
import { clientsRoot, relativeToWorkspace } from "./paths";
import { exists, listDirectories } from "./fs-safe";

export type ClientRecord = {
  name: string;
  slug: string;
  path: string;
  profilePath: string | null;
  vertical: string;
  packageName: string;
  status: string;
  url: string | null;
  location: string | null;
  targetAudience: string | null;
  primaryGoal: string | null;
  nextAction: string;
  latestScore: number | null;
  latestActivity: string | null;
  reportCount: number;
  pdfCount: number;
  markdownCount: number;
  keyFiles: string[];
};

export type ClientProfileInput = {
  businessName: string;
  websiteUrl: string;
  vertical: string;
  location: string;
  packageName: string;
  targetAudience: string;
  primaryGoal: string;
  services: string;
  notes: string;
};

const verticalHints: Array<[string, string[]]> = [
  ["Hospital", ["รพ", "โรงพยาบาล", "hospital", "phyathai"]],
  ["Aesthetic Clinic", ["clinic", "คลินิก", "auramed", "aura"]],
  ["Wellness", ["wellness", "holistic", "zeniq", "longevity"]],
  ["Healthcare", ["mynurz", "health", "care"]],
  ["Hospitality", ["hotel", "resort"]],
  ["Real Estate", ["condo", "property", "real estate"]]
];

function inferVertical(name: string, fileNames: string[]) {
  const haystack = `${name} ${fileNames.join(" ")}`.toLowerCase();
  return (
    verticalHints.find(([, hints]) => hints.some((hint) => haystack.includes(hint.toLowerCase())))?.[0] ??
    "General"
  );
}

function inferPackage(fileNames: string[]) {
  const haystack = fileNames.join(" ").toLowerCase();
  if (haystack.includes("weekly") || haystack.includes("monitor")) return "Retainer";
  if (haystack.includes("proposal")) return "Proposal";
  if (haystack.includes("schema")) return "Schema Setup";
  if (haystack.includes("audit")) return "Audit";
  return "Unassigned";
}

function sanitizeFolderName(value: string) {
  return value
    .trim()
    .replace(/[/:*?"<>|]/g, "-")
    .replace(/\s+/g, " ")
    .slice(0, 80);
}

function profileValue(content: string, label: string) {
  const escaped = label.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const match = content.match(new RegExp(`^[-*]\\s*\\*\\*${escaped}:\\*\\*\\s*(.+)$`, "im"));
  return match?.[1]?.trim() || null;
}

async function readProfile(clientPath: string) {
  const profilePath = path.join(clientPath, "profile.md");
  if (!(await exists(profilePath))) return null;
  const content = await fs.readFile(profilePath, "utf8").catch(() => "");
  return {
    path: profilePath,
    url: profileValue(content, "Website"),
    vertical: profileValue(content, "Vertical"),
    location: profileValue(content, "Location"),
    packageName: profileValue(content, "Package"),
    targetAudience: profileValue(content, "Target Audience"),
    primaryGoal: profileValue(content, "Primary Goal"),
    status: profileValue(content, "Status")
  };
}

function inferNextAction(files: string[], hasProfile: boolean) {
  const haystack = files.join(" ").toLowerCase();
  if (!hasProfile) return "Complete onboarding profile";
  if (!haystack.includes("audit")) return "Run /geo-audit";
  if (!haystack.includes("proposal")) return "Generate proposal";
  if (!haystack.includes("client-report") && !haystack.includes("report")) return "Prepare client report";
  if (!haystack.includes("monitor") && !haystack.includes("weekly")) return "Schedule monitoring";
  return "Review next monthly action";
}

function findScore(content: string) {
  const patterns = [
    /(?:geo score|geo composite score|overall score|คะแนนรวม|คะแนน geo)[^0-9]{0,40}(\d{1,3})\s*(?:\/|out of)\s*100/i,
    /(\d{1,3})\s*\/\s*100[^.\n]{0,60}(?:geo|citability|score|คะแนน)/i
  ];

  for (const pattern of patterns) {
    const match = content.match(pattern);
    if (match) {
      const score = Number(match[1]);
      if (Number.isFinite(score) && score >= 0 && score <= 100) return score;
    }
  }

  return null;
}

async function readScoreFromMarkdown(clientPath: string, fileNames: string[]) {
  const candidates = fileNames
    .filter((fileName) => fileName.toLowerCase().endsWith(".md"))
    .filter((fileName) => /audit|report|score|client/i.test(fileName));

  for (const fileName of candidates) {
    try {
      const content = await fs.readFile(path.join(clientPath, fileName), "utf8");
      const score = findScore(content);
      if (score !== null) return score;
    } catch {
      continue;
    }
  }

  return null;
}

export async function getClients(): Promise<ClientRecord[]> {
  const names = await listDirectories(clientsRoot);

  const clients = await Promise.all(
    names.map(async (name) => {
      const clientPath = path.join(clientsRoot, name);
      const entries = await fs.readdir(clientPath, { withFileTypes: true }).catch(() => []);
      const files = entries.filter((entry) => entry.isFile()).map((entry) => entry.name);
      const stats = await Promise.all(
        files.map(async (fileName) => {
          const fullPath = path.join(clientPath, fileName);
          const stat = await fs.stat(fullPath).catch(() => null);
          return stat ? { fileName, mtime: stat.mtime } : null;
        })
      );
      const validStats = stats.filter(Boolean) as Array<{ fileName: string; mtime: Date }>;
      const latest = validStats.sort((a, b) => b.mtime.getTime() - a.mtime.getTime())[0];
      const markdownFiles = files.filter((fileName) => fileName.toLowerCase().endsWith(".md"));
      const pdfFiles = files.filter((fileName) => fileName.toLowerCase().endsWith(".pdf"));
      const profile = await readProfile(clientPath);
      const hasProfile = Boolean(profile);

      return {
        name,
        slug: encodeURIComponent(name),
        path: relativeToWorkspace(clientPath),
        profilePath: profile ? relativeToWorkspace(profile.path) : null,
        vertical: profile?.vertical ?? inferVertical(name, files),
        packageName: profile?.packageName ?? inferPackage(files),
        status: profile?.status ?? (hasProfile || files.length ? "Active" : "Needs setup"),
        url: profile?.url ?? null,
        location: profile?.location ?? null,
        targetAudience: profile?.targetAudience ?? null,
        primaryGoal: profile?.primaryGoal ?? null,
        nextAction: inferNextAction(files, hasProfile),
        latestScore: await readScoreFromMarkdown(clientPath, files),
        latestActivity: latest?.mtime.toISOString() ?? null,
        reportCount: markdownFiles.length + pdfFiles.length,
        pdfCount: pdfFiles.length,
        markdownCount: markdownFiles.length,
        keyFiles: files
          .filter((fileName) => /\.(md|pdf|pptx|json|html)$/i.test(fileName))
          .sort()
          .slice(0, 8)
      };
    })
  );

  return clients.sort((a, b) => a.name.localeCompare(b.name, "th"));
}

export async function getClientBySlug(slug: string) {
  const decoded = decodeURIComponent(slug);
  const clients = await getClients();
  return clients.find((client) => client.name === decoded) ?? null;
}

export async function getClientFiles(clientName: string) {
  const clientPath = path.join(clientsRoot, clientName);
  const entries = await fs.readdir(clientPath, { withFileTypes: true }).catch(() => []);
  const files = await Promise.all(
    entries
      .filter((entry) => entry.isFile())
      .map(async (entry) => {
        const fullPath = path.join(clientPath, entry.name);
        const stat = await fs.stat(fullPath);
        return {
          name: entry.name,
          path: relativeToWorkspace(fullPath),
          type: path.extname(entry.name).replace(".", "").toUpperCase() || "FILE",
          updatedAt: stat.mtime.toISOString(),
          sizeKb: Math.max(1, Math.round(stat.size / 1024))
        };
      })
  );

  return files.sort((a, b) => Date.parse(b.updatedAt) - Date.parse(a.updatedAt));
}

export async function createClient(formData: FormData) {
  "use server";

  const input: ClientProfileInput = {
    businessName: String(formData.get("businessName") ?? "").trim(),
    websiteUrl: String(formData.get("websiteUrl") ?? "").trim(),
    vertical: String(formData.get("vertical") ?? "").trim(),
    location: String(formData.get("location") ?? "").trim(),
    packageName: String(formData.get("packageName") ?? "").trim(),
    targetAudience: String(formData.get("targetAudience") ?? "").trim(),
    primaryGoal: String(formData.get("primaryGoal") ?? "").trim(),
    services: String(formData.get("services") ?? "").trim(),
    notes: String(formData.get("notes") ?? "").trim()
  };

  if (!input.businessName) {
    throw new Error("Business name is required");
  }

  const folderName = sanitizeFolderName(input.businessName);
  const clientPath = path.join(clientsRoot, folderName);
  if (await exists(clientPath)) {
    throw new Error(`Client folder already exists: ${folderName}`);
  }

  const now = new Date().toISOString();
  await fs.mkdir(clientPath, { recursive: true });
  await fs.writeFile(
    path.join(clientPath, "profile.md"),
    `# ${input.businessName} — Client Profile

Timestamp: ${now}
Version: 1.0

## Overview
- **Business Name:** ${input.businessName}
- **Website:** ${input.websiteUrl || "PENDING"}
- **Vertical:** ${input.vertical || "PENDING"}
- **Location:** ${input.location || "PENDING"}
- **Package:** ${input.packageName || "PENDING"}
- **Status:** Prospect
- **Target Audience:** ${input.targetAudience || "PENDING"}
- **Primary Goal:** ${input.primaryGoal || "PENDING"}

## Services
${input.services || "PENDING"}

## Notes
${input.notes || "PENDING"}

## Recommended First 30 Days
| Week | Action | Priority | Effort |
|------|--------|----------|--------|
| 1 | Complete onboarding and baseline GEO audit | High | กลาง |
| 1 | Check AI crawler access and Schema.org gaps | High | ต่ำ |
| 2 | Generate proposal or implementation sprint plan | High | กลาง |
| 3 | Produce high-citability content and FAQ plan | Medium | กลาง |
| 4 | Prepare client-facing progress report | Medium | ต่ำ |
`,
    "utf8"
  );

  await fs.mkdir(path.join(clientPath, "tasks"), { recursive: true });
  await fs.writeFile(
    path.join(clientPath, "tasks", "README.md"),
    `# ${input.businessName} Tasks

Use GEO OS workflows or ask Codex to create implementation tasks for this client.
`,
    "utf8"
  );

  redirect(`/clients/${encodeURIComponent(folderName)}`);
}
