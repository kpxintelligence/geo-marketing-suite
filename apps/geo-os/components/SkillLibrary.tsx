"use client";

import { Search, Sparkles } from "lucide-react";
import { useMemo, useState } from "react";
import type { SkillRecord } from "@/lib/skills";

const categories = ["All", "GEO", "SEO", "Marketing"];

export function SkillLibrary({ skills }: { skills: SkillRecord[] }) {
  const [query, setQuery] = useState("");
  const [category, setCategory] = useState("All");

  const filtered = useMemo(() => {
    const normalizedQuery = query.trim().toLowerCase();
    return skills.filter((skill) => {
      const categoryMatch = category === "All" || skill.category === category;
      const queryMatch =
        !normalizedQuery ||
        `${skill.name} ${skill.description} ${skill.category}`.toLowerCase().includes(normalizedQuery);
      return categoryMatch && queryMatch;
    });
  }, [category, query, skills]);

  return (
    <section className="panel skill-panel" id="skills">
      <div className="section-head">
        <div>
          <p className="eyebrow">Skill Library</p>
          <h2>คลังคำสั่งทั้งหมด</h2>
        </div>
        <span className="count-pill">{filtered.length}/{skills.length}</span>
      </div>

      <div className="search-row">
        <label className="search-box">
          <Search size={17} aria-hidden="true" />
          <input
            value={query}
            onChange={(event) => setQuery(event.target.value)}
            placeholder="ค้นหา skill, เช่น geo, proposal, schema"
          />
        </label>
      </div>

      <div className="segmented" aria-label="Skill categories">
        {categories.map((item) => (
          <button
            className={item === category ? "active" : ""}
            key={item}
            onClick={() => setCategory(item)}
            type="button"
          >
            {item}
          </button>
        ))}
      </div>

      <div className="skill-list">
        {filtered.slice(0, 36).map((skill) => (
          <article className="skill-row" key={skill.path}>
            <div className="skill-icon">
              <Sparkles size={16} aria-hidden="true" />
            </div>
            <div>
              <h3>/{skill.name}</h3>
              <p>{skill.description}</p>
            </div>
            <span>{skill.category}</span>
          </article>
        ))}
      </div>
    </section>
  );
}
