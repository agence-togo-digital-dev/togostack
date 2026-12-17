#!/usr/bin/env python3
"""Validation complète du référentiel documentaire TOGOSTACK Specifications."""

from __future__ import annotations

import json
import os
import re
import subprocess
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
EXCLUDED_DIR_NAME = "togostack-ui-ux-guidelines"

EIGHT_SECTIONS = [
    "overview",
    "architecture",
    "building-blocks",
    "ai-native",
    "service-patterns",
    "use-cases",
    "sectoral-implementations",
    "compliance",
]

CHAPTER_FILES = [
    "01-description.md",
    "02-version-history.md",
    "03-terminology.md",
    "04-key-functionalities.md",
    "05-functional-requirements.md",
    "06-service-apis.md",
    "07-agent-interfaces.md",
    "08-cross-cutting-requirements.md",
    "09-data-structures.md",
    "10-workflows.md",
    "11-deployment-profiles.md",
    "12-reference-implementation.md",
    "13-tests-and-resources.md",
]


def slugify_heading(text: str) -> str:
    # GitHub / GitBook compatible anchor slug (preserving ASCII lowercase & hyphens)
    text = re.sub(r"[`*_~]", "", text)
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9\s-]", "", text)
    text = re.sub(r"[\s]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    return text


def exact_path_exists(target: Path) -> bool:
    """Case-sensitive existence check even on Windows."""
    if not target.exists():
        return False
    cur = ROOT
    try:
        rel = target.resolve().relative_to(ROOT.resolve())
    except ValueError:
        return target.exists()
    for part in rel.parts:
        entries = os.listdir(cur)
        if part not in entries:
            return False
        cur = cur / part
    return True


def strip_code_blocks(text: str) -> list[str]:
    out = []
    in_fence = False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return out


def extract_headings(md_path: Path) -> tuple[list[str], set[str]]:
    lines = strip_code_blocks(md_path.read_text(encoding="utf-8"))
    h1s = []
    anchors = set()
    counts: dict[str, int] = {}
    for line in lines:
        m = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if m:
            level = len(m.group(1))
            title = m.group(2)
            if level == 1:
                h1s.append(title)
            slug = slugify_heading(title)
            if slug in counts:
                counts[slug] += 1
                anchors.add(f"{slug}-{counts[slug]}")
            else:
                counts[slug] = 0
                anchors.add(slug)
    return h1s, anchors


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Check 8 sections & sectoral level parity
    for sec in EIGHT_SECTIONS:
        if not (DOCS / sec).is_dir():
            errors.append(f"Rubrique manquante : docs/{sec}")
    for sector in ["health", "agriculture"]:
        sdir = DOCS / "sectoral-implementations" / sector
        if not sdir.is_dir():
            errors.append(f"Secteur manquant au niveau sectoral-implementations/{sector}")
        else:
            mds = [p for p in sdir.glob("*.md")]
            if len(mds) != 12:
                errors.append(f"Secteur {sector}: attendu 12 pages, trouvé {len(mds)}")

    # 2. Check 23 building blocks, 23 unique IDs, 23 READMEs, 299 chapters
    catalog = json.loads((ROOT / "scripts" / "building-blocks.json").read_text(encoding="utf-8"))
    if len(catalog) != 23:
        errors.append(f"Attendu 23 briques dans building-blocks.json, trouvé {len(catalog)}")
    seen_ids = set()
    seen_slugs = set()
    chapter_count = 0
    for bb in catalog:
        if bb["id"] in seen_ids:
            errors.append(f"Identifiant brique dupliqué : {bb['id']}")
        seen_ids.add(bb["id"])
        if bb["slug"] in seen_slugs:
            errors.append(f"Slug brique dupliqué : {bb['slug']}")
        seen_slugs.add(bb["slug"])
        bdir = DOCS / "building-blocks" / bb["slug"]
        if not (bdir / "README.md").is_file():
            errors.append(f"README.md manquant pour brique {bb['slug']}")
        for ch in CHAPTER_FILES:
            if not (bdir / ch).is_file():
                errors.append(f"Chapitre manquant : docs/building-blocks/{bb['slug']}/{ch}")
            else:
                chapter_count += 1
    if chapter_count != 299:
        errors.append(f"Attendu 299 chapitres de briques, trouvé {chapter_count}")

    # 3. Check required requirements/articles coverage
    a3_text = (DOCS / "overview" / "specification-process.md").read_text(encoding="utf-8")
    for i in range(1, 31):
        if f"PRO-{i:02d}" not in a3_text:
            errors.append(f"Référence PRO-{i:02d} absente de overview/specification-process.md")

    b2_text = (DOCS / "overview" / "guiding-principles.md").read_text(encoding="utf-8")
    for i in range(1, 9):
        if f"P{i}" not in b2_text:
            errors.append(f"Principe P{i} absent de overview/guiding-principles.md")

    b5_text = (DOCS / "architecture" / "cross-cutting-requirements.md").read_text(encoding="utf-8")
    for prefix, count in [("ARC", 13), ("SEC", 15), ("DAT", 16), ("QUA", 14), ("DEP", 8)]:
        for i in range(1, count + 1):
            if f"{prefix}-{i:02d}" not in b5_text:
                errors.append(f"Exigence {prefix}-{i:02d} absente de architecture/cross-cutting-requirements.md")

    b6_text = (DOCS / "ai-native" / "ai-native-contract.md").read_text(encoding="utf-8")
    for prefix, count in [("IA", 13), ("AGT", 14)]:
        for i in range(1, count + 1):
            if f"{prefix}-{i:02d}" not in b6_text:
                errors.append(f"Exigence {prefix}-{i:02d} absente de ai-native/ai-native-contract.md")

    id_all = "\n".join(p.read_text(encoding="utf-8") for p in (DOCS / "building-blocks" / "identity").glob("*.md"))
    for i in range(1, 31):
        if f"FR-{i:02d}" not in id_all:
            errors.append(f"Identité: FR-{i:02d} manquant")
    for i in range(1, 8):
        if f"CFR-{i:02d}" not in id_all:
            errors.append(f"Identité: CFR-{i:02d} manquant")
    for i in range(1, 13):
        if f"T-{i:02d}" not in id_all:
            errors.append(f"Identité: T-{i:02d} manquant")

    med_all = "\n".join(p.read_text(encoding="utf-8") for p in (DOCS / "building-blocks" / "information-mediator").glob("*.md"))
    for i in range(1, 7):
        if f"CR-{i:02d}" not in med_all:
            errors.append(f"Médiateur: CR-{i:02d} manquant")
    for i in range(1, 41):
        if f"FR-{i:02d}" not in med_all:
            errors.append(f"Médiateur: FR-{i:02d} manquant")
    for i in range(1, 19):
        if f"T-{i:02d}" not in med_all:
            errors.append(f"Médiateur: T-{i:02d} manquant")

    # 4. Validate YAML configs
    gb_root = yaml.safe_load((ROOT / ".gitbook.yaml").read_text(encoding="utf-8"))
    root_dir = (ROOT / gb_root["root"]).resolve()
    if not root_dir.is_dir():
        errors.append(f".gitbook.yaml root inexistant : {gb_root['root']}")
    for k in ["readme", "summary"]:
        if not (root_dir / gb_root["structure"][k]).is_file():
            errors.append(f".gitbook.yaml structure.{k} introuvable")
    for src_r, dst_r in gb_root.get("redirects", {}).items():
        if EXCLUDED_DIR_NAME in src_r or EXCLUDED_DIR_NAME in dst_r:
            errors.append(f"Redirection interdite vers/depuis {EXCLUDED_DIR_NAME}: {src_r} -> {dst_r}")
        if not (root_dir / dst_r).is_file():
            errors.append(f"Cible de redirection .gitbook.yaml introuvable : {dst_r}")

    gdocs = yaml.safe_load((ROOT / "gitbook-docs.yaml").read_text(encoding="utf-8"))
    secs = gdocs["site"]["structure"]
    keys = set()
    def_secs = 0
    dirs_seen = []
    for s in secs:
        if s["key"] in keys:
            errors.append(f"Clé dupliquée gitbook-docs.yaml : {s['key']}")
        keys.add(s["key"])
        if s.get("default"):
            def_secs += 1
        def_sp = 0
        for sp in s.get("children", []):
            if sp["key"] in keys:
                errors.append(f"Clé dupliquée gitbook-docs.yaml : {sp['key']}")
            keys.add(sp["key"])
            if sp.get("default"):
                def_sp += 1
            d = sp["content"]["directory"]
            if ".." in d or EXCLUDED_DIR_NAME in d:
                errors.append(f"Chemin interdit dans gitbook-docs.yaml : {d}")
            dp = (ROOT / d).resolve()
            if not dp.is_dir():
                errors.append(f"Répertoire gitbook-docs.yaml inexistant : {d}")
            dirs_seen.append(dp)
            if not (dp / ".gitbook.yaml").is_file() or not (dp / "SUMMARY.md").is_file():
                errors.append(f"Configuration par espace manquante dans {d}")
        if def_sp != 1:
            errors.append(f"Section {s['key']} doit avoir exactement 1 espace par défaut")
    if def_secs != 1:
        errors.append("gitbook-docs.yaml doit marquer exactement 1 section default: true")

    # 5. Validate SVG canonical + copies
    canon_svg_path = ROOT / "_templates" / "assets" / "coming-soon.svg"
    canon_svg_bytes = canon_svg_path.read_bytes()
    try:
        svg_root = ET.fromstring(canon_svg_bytes)
        if "viewBox" not in svg_root.attrib:
            errors.append("coming-soon.svg sans attribut viewBox")
        svg_txt = canon_svg_bytes.decode("utf-8").lower()
        for forbidden in ["<text", "<script", "<animate", "@keyframes", "font-family"]:
            if forbidden in svg_txt:
                errors.append(f"coming-soon.svg contient un élément interdit : {forbidden}")
    except ET.ParseError as exc:
        errors.append(f"coming-soon.svg XML invalide : {exc}")

    for svg_file in DOCS.rglob("coming-soon.svg"):
        if svg_file.read_bytes() != canon_svg_bytes:
            errors.append(f"Copie SVG divergente de la source unique : {svg_file.relative_to(ROOT)}")

    # 6. Scan all published Markdown files in docs/ for H1, path casing, links, anchors, images, mermaid, leaks
    heading_cache: dict[Path, tuple[list[str], set[str]]] = {}
    all_docs_md = sorted(DOCS.rglob("*.md"))
    for md in all_docs_md:
        h1s, anchors = extract_headings(md)
        heading_cache[md.resolve()] = (h1s, anchors)
        if len(h1s) != 1:
            errors.append(f"Un seul H1 attendu dans {md.relative_to(ROOT)}, trouvé {len(h1s)}")

        # Check path casing (lowercase kebab-case except README.md, SUMMARY.md)
        rel = md.relative_to(DOCS)
        for part in rel.parts[:-1]:
            if not re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*$", part):
                errors.append(f"Nom de dossier non conforme kebab-case : {rel}")
        fname = rel.name
        if fname not in {"README.md", "SUMMARY.md"} and not re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*\.md$", fname):
            errors.append(f"Nom de fichier non conforme kebab-case : {rel}")

    link_re = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
    secret_patterns = [
        re.compile(r"sk-[A-Za-z0-9]{20,}"),
        re.compile(r"ghp_[A-Za-z0-9]{20,}"),
        re.compile(r"AKIA[0-9A-Z]{16}"),
        re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    ]
    forbidden_refs = [
        EXCLUDED_DIR_NAME,
        "_sources",
        "PROMPT_TOGOSTACK_GitBook",
        "_templates",
        "reports/",
        "Note de provenance",
        "Famille :",
        "Livrable :",
        "Version source :",
        "État A3 :",
        "Disponibilité :",
        "Plan de travail à valider",
        "Écart de comptage",
        "en autonomie",
        "reprise brute issue du clone amont",
    ]

    for md in all_docs_md:
        raw = md.read_text(encoding="utf-8")
        for pat in secret_patterns:
            if pat.search(raw):
                errors.append(f"Motif sensible détecté dans {md.relative_to(ROOT)}")
        for forb in forbidden_refs:
            if forb in raw:
                errors.append(f"Référence interdite '{forb}' dans {md.relative_to(ROOT)}")
        # Check no parenthetical deliverable codes (A1..J13) in SUMMARY.md, headings, or link labels
        code_paren = re.compile(r"\([A-J]\d{1,2}(?:[\s,–/&+-]+[A-J]?\d{1,2})*(?:\s*§[^)]*)?\)")
        for ln_no, ln in enumerate(strip_code_blocks(raw), 1):
            if md.name == "SUMMARY.md" or ln.lstrip().startswith("#"):
                if code_paren.search(ln):
                    errors.append(f"Code livrable entre parenthèses dans titre/sommaire ({md.relative_to(ROOT)}:{ln_no})")
            for _is_img, lbl, _href in link_re.findall(ln):
                if code_paren.search(lbl):
                    errors.append(f"Code livrable entre parenthèses dans libellé de lien ({md.relative_to(ROOT)}:{ln_no})")

        # Mermaid fence check
        fences = re.findall(r"```mermaid\s*\n(.*?)```", raw, flags=re.DOTALL)
        if raw.count("```mermaid") != len(fences):
            errors.append(f"Bloc Mermaid non fermé dans {md.relative_to(ROOT)}")
        for blk in fences:
            if not blk.strip():
                errors.append(f"Bloc Mermaid vide dans {md.relative_to(ROOT)}")

        lines_no_code = "\n".join(strip_code_blocks(raw))
        for is_img, _label, href in link_re.findall(lines_no_code):
            if href.startswith(("http://", "https://", "mailto:")):
                continue
            href_clean = unquote(href)
            if href_clean.startswith("#"):
                target_md = md.resolve()
                frag = href_clean[1:]
                _, anchors = heading_cache[target_md]
                if frag and frag not in anchors:
                    errors.append(f"Ancre locale introuvable #{frag} dans {md.relative_to(ROOT)}")
                continue
            path_part, _, frag = href_clean.partition("#")
            target = (md.parent / path_part).resolve()
            try:
                target.relative_to(DOCS.resolve())
            except ValueError:
                errors.append(f"Lien sortant de docs/ : {href} dans {md.relative_to(ROOT)}")
                continue
            if not exact_path_exists(target):
                errors.append(f"Lien ou image cassé ({href}) dans {md.relative_to(ROOT)}")
                continue
            if not is_img and target.suffix == ".md" and frag:
                _, anchors = heading_cache.get(target, ([], set()))
                if frag not in anchors:
                    errors.append(f"Ancre cible introuvable {href} dans {md.relative_to(ROOT)}")

    # 7. Orphan page check against docs/SUMMARY.md (and verify no empty BB chapters in SUMMARY.md)
    summary_text = (DOCS / "SUMMARY.md").read_text(encoding="utf-8")
    summary_links = set()
    for is_img, _label, href in link_re.findall(summary_text):
        if not is_img and not href.startswith(("http://", "https://")):
            p = (DOCS / unquote(href.split("#")[0])).resolve()
            summary_links.add(p)

    # Check empty BBs are NOT listed with 13 chapters in SUMMARY.md
    for bb in catalog:
        if bb["availability"] == "À venir":
            for ch in CHAPTER_FILES:
                p = (DOCS / "building-blocks" / bb["slug"] / ch).resolve()
                if p in summary_links:
                    errors.append(f"Chapitre vide exposé dans SUMMARY.md : {p.relative_to(DOCS)}")

    planned_exceptions = {(DOCS / "SUMMARY.md").resolve()}
    for sec in EIGHT_SECTIONS:
        planned_exceptions.add((DOCS / sec / "SUMMARY.md").resolve())
    for bb in catalog:
        if bb["availability"] == "À venir":
            for ch in CHAPTER_FILES:
                planned_exceptions.add((DOCS / "building-blocks" / bb["slug"] / ch).resolve())

    orphans = [p for p in all_docs_md if p.resolve() not in summary_links and p.resolve() not in planned_exceptions]
    if orphans:
        for o in orphans:
            errors.append(f"Page orpheline non prévue dans docs/SUMMARY.md : {o.relative_to(DOCS)}")

    # 8. Git tracking checks for excluded sources
    ls_files = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines()
    for tracked in ls_files:
        if tracked.startswith("_sources/") or tracked == "PROMPT_TOGOSTACK_GitBook.md":
            errors.append(f"Fichier sensible suivi dans Git : {tracked}")

    if not (ROOT / "LICENSE.txt").is_file():
        errors.append("LICENSE.txt manquant à la racine")
    if not (ROOT / "_reference" / "govstack").is_dir():
        errors.append("_reference/govstack/ manquant")

    print(f"Pages Markdown dans docs/ : {len(all_docs_md)}")
    print(f"Pages publiées dans docs/SUMMARY.md : {len(summary_links)}")
    print(f"Exceptions prévues (manifests + 273 chapitres vides) : {len(planned_exceptions)}")
    print(f"Orphelines non prévues : {len(orphans)}")
    print(f"Avertissements : {len(warnings)}")
    for w in warnings:
        print("  WARN:", w)
    print(f"Erreurs : {len(errors)}")
    for e in errors:
        print("  ERR:", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
