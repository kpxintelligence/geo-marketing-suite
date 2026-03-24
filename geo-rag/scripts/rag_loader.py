#!/usr/bin/env python3
"""
GEO RAG Knowledge Loader
Detects business domain and loads relevant knowledge base for schema generation.

Usage:
    python3 rag_loader.py --domain "Medical_Wellness"
    python3 rag_loader.py --query "คลินิกเสริมความงาม สุขุมวิท"
    python3 rag_loader.py --url "https://example-clinic.com"
    python3 rag_loader.py --list-domains
"""

import argparse
import json
import os
import sys
from pathlib import Path

# Base path for knowledge database
SCRIPT_DIR = Path(__file__).parent
RAG_DB_DIR = SCRIPT_DIR.parent / "GEO_RAG_Database"
SCHEMA_DIR = SCRIPT_DIR.parent / "schema"

# Domain aliases for flexible matching
DOMAIN_ALIASES = {
    # Medical & Wellness
    "medical": "Medical_Wellness",
    "wellness": "Medical_Wellness",
    "clinic": "Medical_Wellness",
    "hospital": "Medical_Wellness",
    "คลินิก": "Medical_Wellness",
    "โรงพยาบาล": "Medical_Wellness",
    "สปา": "Medical_Wellness",
    "เสริมความงาม": "Medical_Wellness",
    "stem cell": "Medical_Wellness",
    "aesthetic": "Medical_Wellness",
    "anti-aging": "Medical_Wellness",
    "iv therapy": "Medical_Wellness",
    "botox": "Medical_Wellness",
    "filler": "Medical_Wellness",
    "laser": "Medical_Wellness",
    "dental": "Medical_Wellness",
    "ทันตกรรม": "Medical_Wellness",

    # Pet Care & Hotels
    "pet": "Pet_Care_Hotels",
    "dog": "Pet_Care_Hotels",
    "cat": "Pet_Care_Hotels",
    "kennel": "Pet_Care_Hotels",
    "boarding": "Pet_Care_Hotels",
    "grooming": "Pet_Care_Hotels",
    "สัตว์เลี้ยง": "Pet_Care_Hotels",
    "สุนัข": "Pet_Care_Hotels",
    "แมว": "Pet_Care_Hotels",
    "ฝากเลี้ยง": "Pet_Care_Hotels",
    "อาบน้ำตัดขน": "Pet_Care_Hotels",
    "โรงแรมสัตว์": "Pet_Care_Hotels",
    "pet hotel": "Pet_Care_Hotels",

    # Premium Dining
    "restaurant": "Premium_Dining",
    "dining": "Premium_Dining",
    "chef": "Premium_Dining",
    "omakase": "Premium_Dining",
    "michelin": "Premium_Dining",
    "ร้านอาหาร": "Premium_Dining",
    "fine dining": "Premium_Dining",
    "bistro": "Premium_Dining",
    "wine bar": "Premium_Dining",
    "tasting menu": "Premium_Dining",
    "โอมากาเสะ": "Premium_Dining",
    "มิชลิน": "Premium_Dining",

    # Real Estate & Longevity
    "real estate": "Real_Estate_Longevity",
    "senior living": "Real_Estate_Longevity",
    "retirement": "Real_Estate_Longevity",
    "longevity": "Real_Estate_Longevity",
    "wellness village": "Real_Estate_Longevity",
    "อสังหา": "Real_Estate_Longevity",
    "ผู้สูงอายุ": "Real_Estate_Longevity",
    "บ้านพัก": "Real_Estate_Longevity",
    "คอนโด": "Real_Estate_Longevity",
    "หมู่บ้าน": "Real_Estate_Longevity",
    "senior": "Real_Estate_Longevity",
    "assisted living": "Real_Estate_Longevity",
}

CANONICAL_DOMAINS = [
    "Medical_Wellness",
    "Pet_Care_Hotels",
    "Premium_Dining",
    "Real_Estate_Longevity",
]


def detect_domain(query: str) -> str | None:
    """Detect domain from a query string using keyword matching."""
    query_lower = query.lower()
    for alias, domain in DOMAIN_ALIASES.items():
        if alias in query_lower:
            return domain
    return None


def load_knowledge(domain: str) -> dict:
    """Load all knowledge files for a given domain."""
    domain_dir = RAG_DB_DIR / domain

    if not domain_dir.exists():
        return {"error": f"Domain directory not found: {domain_dir}"}

    result = {
        "domain": domain,
        "files_loaded": [],
        "standards": None,
        "keywords": None,
        "faq": None,
    }

    # Load standards.md (required)
    standards_file = domain_dir / "standards.md"
    if standards_file.exists():
        result["standards"] = standards_file.read_text(encoding="utf-8")
        result["files_loaded"].append(str(standards_file))

    # Load keywords.md (optional)
    keywords_file = domain_dir / "keywords.md"
    if keywords_file.exists():
        result["keywords"] = keywords_file.read_text(encoding="utf-8")
        result["files_loaded"].append(str(keywords_file))

    # Load faq.md (optional)
    faq_file = domain_dir / "faq.md"
    if faq_file.exists():
        result["faq"] = faq_file.read_text(encoding="utf-8")
        result["files_loaded"].append(str(faq_file))

    return result


def load_schema_template(domain: str) -> dict:
    """Load schema template JSON for a given domain."""
    domain_to_file = {
        "Medical_Wellness": "medical-wellness.json",
        "Pet_Care_Hotels": "pet-care-hotels.json",
        "Premium_Dining": "premium-dining.json",
        "Real_Estate_Longevity": "real-estate-longevity.json",
    }

    filename = domain_to_file.get(domain)
    if not filename:
        return {"error": f"No schema template for domain: {domain}"}

    schema_file = SCHEMA_DIR / filename
    if not schema_file.exists():
        return {"error": f"Schema template not found: {schema_file}"}

    with open(schema_file, encoding="utf-8") as f:
        return json.load(f)


def main():
    parser = argparse.ArgumentParser(description="GEO RAG Knowledge Loader")
    parser.add_argument("--domain", help="Canonical domain name (e.g., Medical_Wellness)")
    parser.add_argument("--query", help="Free-text query to detect domain from")
    parser.add_argument("--url", help="URL to detect domain from")
    parser.add_argument("--list-domains", action="store_true", help="List all available domains")
    parser.add_argument("--schema", action="store_true", help="Also output schema template")
    parser.add_argument("--json", action="store_true", help="Output as JSON")

    args = parser.parse_args()

    if args.list_domains:
        print("Available domains:")
        for d in CANONICAL_DOMAINS:
            domain_dir = RAG_DB_DIR / d
            status = "✅" if domain_dir.exists() else "❌"
            print(f"  {status} {d}")
        print(f"\nKnowledge base: {RAG_DB_DIR}")
        print(f"Schema templates: {SCHEMA_DIR}")
        return

    # Determine domain
    domain = None
    if args.domain:
        if args.domain in CANONICAL_DOMAINS:
            domain = args.domain
        else:
            domain = detect_domain(args.domain)
    elif args.query:
        domain = detect_domain(args.query)
    elif args.url:
        domain = detect_domain(args.url)

    if not domain:
        print("❌ Could not detect domain.", file=sys.stderr)
        print("Available domains:", ", ".join(CANONICAL_DOMAINS), file=sys.stderr)
        print("Try: --domain Medical_Wellness  or  --query 'คลินิกเสริมความงาม'", file=sys.stderr)
        sys.exit(1)

    # Load knowledge
    knowledge = load_knowledge(domain)

    if args.json:
        output = {"knowledge": knowledge}
        if args.schema:
            output["schema_template"] = load_schema_template(domain)
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        print(f"━━━ Domain: {domain} ━━━")
        print(f"Files loaded: {len(knowledge['files_loaded'])}")
        for f in knowledge["files_loaded"]:
            print(f"  📄 {f}")

        if knowledge.get("standards"):
            print(f"\n━━━ Standards ({len(knowledge['standards'])} chars) ━━━")
            print(knowledge["standards"][:500] + "..." if len(knowledge["standards"]) > 500 else knowledge["standards"])

        if args.schema:
            template = load_schema_template(domain)
            print(f"\n━━━ Schema Template ━━━")
            print(json.dumps(template, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
