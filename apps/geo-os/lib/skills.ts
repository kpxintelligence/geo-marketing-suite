import fs from "node:fs/promises";
import path from "node:path";
import { listDirectories } from "./fs-safe";
import { skillsRoot } from "./paths";

export type SkillRecord = {
  name: string;
  description: string;
  category: string;
  path: string;
};

function readFrontmatter(content: string) {
  if (!content.startsWith("---")) return { name: "", description: "" };
  const end = content.indexOf("\n---", 3);
  if (end === -1) return { name: "", description: "" };
  const frontmatter = content.slice(3, end);
  const name = frontmatter.match(/^name:\s*["']?(.+?)["']?\s*$/m)?.[1]?.trim() ?? "";
  const description =
    frontmatter.match(/^description:\s*["']?(.+?)["']?\s*$/m)?.[1]?.trim() ?? "";
  return { name, description };
}

function categorize(name: string, description: string) {
  const text = `${name} ${description}`.toLowerCase();
  if (name.startsWith("geo")) return "GEO";
  if (name.startsWith("market") || /copy|email|ads|brand|launch|social/.test(text)) return "Marketing";
  if (/seo|schema|core-web-vitals|site-architecture|performance/.test(text)) return "SEO";
  if (/cro|conversion|signup|paywall|form|popup|ab-test/.test(text)) return "CRO";
  if (/client|proposal|weekly|delivery|automation|flowaccount|slack|discord|notion/.test(text)) return "Agency Ops";
  if (/claim|hospital|icd|opd|icu|surgery|chemo|dialysis|ucep/.test(text)) return "Hospital Ops";
  if (/firecrawl|browser|pdf|youtube|obsidian|react|web-builder/.test(text)) return "Utility";
  return "Other";
}

export async function getSkills(): Promise<SkillRecord[]> {
  const directories = await listDirectories(skillsRoot);

  const skills = await Promise.all(
    directories.map(async (directory) => {
      const skillPath = path.join(skillsRoot, directory, "SKILL.md");
      try {
        const content = await fs.readFile(skillPath, "utf8");
        const frontmatter = readFrontmatter(content);
        const name = frontmatter.name || directory;
        const description = frontmatter.description || "No description available.";

        return {
          name,
          description,
          category: categorize(name, description),
          path: skillPath
        };
      } catch {
        return null;
      }
    })
  );

  return (skills.filter(Boolean) as SkillRecord[]).sort((a, b) => a.name.localeCompare(b.name));
}
