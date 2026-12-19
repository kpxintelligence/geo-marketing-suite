import { createClient } from "@/lib/clients";

const verticals = [
  "Aesthetic Clinic",
  "Hospital",
  "Hotel & Hospitality",
  "Real Estate",
  "Wellness & Longevity",
  "Healthcare",
  "Other"
];

const packages = [
  "GEO Starter Audit",
  "GEO Growth Retainer",
  "Schema Setup",
  "Content Package",
  "Full Agency",
  "To be decided"
];

export function NewClientForm() {
  return (
    <form action={createClient} className="entity-form">
      <section>
        <p className="eyebrow">Step 1</p>
        <h2>ข้อมูลพื้นฐาน</h2>
        <div className="form-grid two">
          <label>
            <span>ชื่อธุรกิจ / Brand name</span>
            <input name="businessName" required placeholder="เช่น WellGlo Clinic" />
          </label>
          <label>
            <span>Website URL</span>
            <input name="websiteUrl" placeholder="https://example.com" type="url" />
          </label>
          <label>
            <span>Vertical</span>
            <select name="vertical" defaultValue="Aesthetic Clinic">
              {verticals.map((vertical) => (
                <option key={vertical} value={vertical}>
                  {vertical}
                </option>
              ))}
            </select>
          </label>
          <label>
            <span>Location</span>
            <input name="location" placeholder="เช่น Bangkok / Phuket / BTS Phrom Phong" />
          </label>
        </div>
      </section>

      <section>
        <p className="eyebrow">Step 2</p>
        <h2>Commercial context</h2>
        <div className="form-grid two">
          <label>
            <span>Package</span>
            <select name="packageName" defaultValue="GEO Starter Audit">
              {packages.map((packageName) => (
                <option key={packageName} value={packageName}>
                  {packageName}
                </option>
              ))}
            </select>
          </label>
          <label>
            <span>Target audience</span>
            <input name="targetAudience" placeholder="คนไทย, expat, medical tourism, นักลงทุน" />
          </label>
        </div>
        <label>
          <span>Primary goal</span>
          <textarea
            name="primaryGoal"
            placeholder="อยากให้ AI แนะนำแบรนด์นี้ในคำถามแบบไหน"
            rows={3}
          />
        </label>
      </section>

      <section>
        <p className="eyebrow">Step 3</p>
        <h2>บริการและ note</h2>
        <label>
          <span>บริการหลัก 3-5 อย่าง</span>
          <textarea name="services" placeholder="- Botox\n- Skin laser\n- Facial treatment" rows={5} />
        </label>
        <label>
          <span>Notes / Constraints</span>
          <textarea name="notes" placeholder="ข้อมูลที่ต้องระวัง เช่น claim, ราคา, license, ภาษา" rows={4} />
        </label>
      </section>

      <div className="form-actions">
        <button type="submit">Create client profile</button>
      </div>
    </form>
  );
}
