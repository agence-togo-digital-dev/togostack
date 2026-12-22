#!/usr/bin/env python3
"""Validation complète du référentiel documentaire TOGOSTACK Specifications."""

from __future__ import annotations

import json
import os
import re
import subprocess
import unicodedata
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

VALIDATED_CHAPTER_FILES = [
    "1-historique-des-versions.md",
    "2-description.md",
    "3-terminologie.md",
    "4-fonctionnalites-cles.md",
    "5-exigences-transversales.md",
    "6-exigences-fonctionnelles.md",
    "7-modele-de-donnees.md",
    "8-api-de-service.md",
    "9-flux-internes.md",
    "10-gouvernance-et-admission.md",
    "11-points-ouverts.md",
    "12-references.md",
]


def slugify_heading(text: str) -> str:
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
        if s.startswith("```") or s.startswith("````"):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return out


def strip_html_comments(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)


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


def check_range(errors: list[str], text: str, prefix: str, start: int, end: int, label: str) -> None:
    for i in range(start, end + 1):
        code = f"{prefix}-{i:02d}"
        if code not in text:
            errors.append(f"Référence {code} absente de {label}")


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Check directories & sectoral parity on disk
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

    # 2. Check 24 building blocks (13 validées × 12 chapitres + 11 commentées × 13 chapitres)
    catalog = json.loads((ROOT / "scripts" / "building-blocks.json").read_text(encoding="utf-8"))
    validated_bbs = [bb for bb in catalog if bb["availability"] == "Documentée"]
    commented_bbs = [bb for bb in catalog if bb["availability"] == "Commentée"]
    if len(validated_bbs) != 13:
        errors.append(f"Attendu 13 briques validées, trouvé {len(validated_bbs)}")
    if len(commented_bbs) != 11:
        errors.append(f"Attendu 11 briques commentées, trouvé {len(commented_bbs)}")

    for bb in catalog:
        bdir = DOCS / "building-blocks" / bb["slug"]
        if not (bdir / "README.md").is_file():
            errors.append(f"README.md manquant pour brique {bb['slug']}")
        expected_chs = VALIDATED_CHAPTER_FILES if bb["availability"] == "Documentée" else CHAPTER_FILES
        for ch in expected_chs:
            if not (bdir / ch).is_file():
                errors.append(f"Chapitre manquant : docs/building-blocks/{bb['slug']}/{ch}")

    for extra_doc in ["common-foundation.md", "sheet-template.md", "README.md"]:
        if not (DOCS / "building-blocks" / extra_doc).is_file():
            errors.append(f"Document manquant : docs/building-blocks/{extra_doc}")

    # 3. Check Socle commun & 13 validated BB requirement prefixes
    soc_text = (DOCS / "building-blocks" / "common-foundation.md").read_text(encoding="utf-8")
    for pref, st, en in [
        ("SOC-SEC", 1, 11), ("SOC-AUT", 1, 4), ("SOC-DON", 1, 4),
        ("SOC-JRN", 1, 3), ("SOC-DSP", 1, 4), ("SOC-INC", 1, 3),
        ("SOC-STD", 1, 5), ("SOC-NOM", 1, 6), ("SOC-IA", 1, 4), ("SOC-CTR", 1, 2),
    ]:
        check_range(errors, soc_text, pref, st, en, "building-blocks/common-foundation.md")

    for bb in validated_bbs:
        code = bb["code"]
        bb_txt = "\n".join(p.read_text(encoding="utf-8") for p in (DOCS / "building-blocks" / bb["slug"]).glob("*.md"))
        if not re.search(rf"\b{code}-[A-Z]+-\d+\b", bb_txt):
            errors.append(f"Aucune exigence {code}-* trouvée dans docs/building-blocks/{bb['slug']}/")

    if not (DOCS / "building-blocks" / "identity" / "assets" / "identite-modele-entites.png").is_file():
        errors.append("Diagramme Identité manquant : assets/identite-modele-entites.png")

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
    if len(secs) < 1:
        errors.append("gitbook-docs.yaml doit contenir au moins 1 section active")
    keys = set()
    def_secs = 0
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
            if not (dp / ".gitbook.yaml").is_file() or not (dp / "SUMMARY.md").is_file():
                errors.append(f"Configuration par espace manquante dans {d}")
        if def_sp != 1:
            errors.append(f"Section {s['key']} doit avoir exactement 1 espace par défaut")
    if def_secs != 1:
        errors.append("gitbook-docs.yaml doit marquer exactement 1 section default: true")

    # 5. Aucune illustration coming-soon.svg dans docs/
    for svg_file in DOCS.rglob("coming-soon.svg"):
        errors.append(f"Illustration coming-soon.svg interdite dans docs/ : {svg_file.relative_to(ROOT)}")

    # 6. Scan all Markdown files in docs/
    heading_cache: dict[Path, tuple[list[str], set[str]]] = {}
    all_docs_md = sorted(DOCS.rglob("*.md"))
    for md in all_docs_md:
        h1s, anchors = extract_headings(md)
        heading_cache[md.resolve()] = (h1s, anchors)
        if len(h1s) != 1:
            errors.append(f"Un seul H1 attendu dans {md.relative_to(ROOT)}, trouvé {len(h1s)}")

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
        "Directive.md",
        "_templates",
        "reports/",
        "coming-soon.svg",
        "Note de provenance",
        "Famille :",
        "Disponibilité :",
        "en hypothèse",
        "Plan de travail à valider",
        "Écart de comptage",
        "en autonomie",
        "reprise brute issue du clone amont",
    ]
    directive_pat = re.compile(
        r"\bIA native\b|\bagent humain\b|^\s*[-*]\s+\*\*[^*\n]+\*\*\s*:|"
        r"\battesté[es]*\b|\bconsigné[es]*\b|\brobuste[s]?\b|\bholistique[s]?\b|"
        r"\bsynergie[s]?\b|\blevier[s]?\b|\bincontournable[s]?\b|\bvéritable[s]?\b|"
        r"\bcrucial[es]*\b|\bessentiel[les]*\b|\ben effet\b|^\s*par ailleurs\b|"
        r"^\s*ainsi[, ]|\bafin de garantir\b|\bforce est de constater\b|\bn'hésitez pas\b|"
        r"\bau niveau de\b",
        re.IGNORECASE | re.MULTILINE,
    )

    validated_bb_slugs = {bb["slug"] for bb in validated_bbs}
    for md in all_docs_md:
        raw = md.read_text(encoding="utf-8")
        for pat in secret_patterns:
            if pat.search(raw):
                errors.append(f"Motif sensible détecté dans {md.relative_to(ROOT)}")
        for forb in forbidden_refs:
            if forb in raw:
                errors.append(f"Référence interdite '{forb}' dans {md.relative_to(ROOT)}")

        rel_posix = md.relative_to(DOCS).as_posix()
        is_zip_bb = (
            rel_posix in {"building-blocks/README.md", "building-blocks/common-foundation.md", "building-blocks/sheet-template.md"}
            or any(rel_posix.startswith(f"building-blocks/{s}/") for s in validated_bb_slugs)
        )
        if not is_zip_bb:
            if "—" in raw:
                errors.append(f"Tiret cadratin (—) détecté dans {md.relative_to(ROOT)}")
            m_dir = directive_pat.search(raw)
            if m_dir:
                errors.append(f"Terme ou tournure proscrit(e) '{m_dir.group(0).strip()}' dans {md.relative_to(ROOT)}")

        code_paren = re.compile(r"\([A-J]\d{1,2}(?:[\s,–/&+-]+[A-J]?\d{1,2})*(?:\s*§[^)]*)?\)")
        for ln_no, ln in enumerate(strip_code_blocks(raw), 1):
            if md.name == "SUMMARY.md" or ln.lstrip().startswith("#"):
                if code_paren.search(ln):
                    errors.append(f"Code livrable entre parenthèses dans titre/sommaire ({md.relative_to(ROOT)}:{ln_no})")
            for _is_img, lbl, _href in link_re.findall(ln):
                if code_paren.search(lbl):
                    errors.append(f"Code livrable entre parenthèses dans libellé de lien ({md.relative_to(ROOT)}:{ln_no})")

        if raw.lstrip().startswith("<!-- GENERATED:TEMPLATE -->"):
            non_empty = [ln for ln in raw.splitlines()[1:] if ln.strip()]
            if len(non_empty) > 3:
                errors.append(f"Page À venir de plus de 3 lignes : {md.relative_to(ROOT)}")

        fences = re.findall(r"```mermaid\s*\n(.*?)```", raw, flags=re.DOTALL)
        if raw.count("```mermaid") != len(fences):
            errors.append(f"Bloc Mermaid non fermé dans {md.relative_to(ROOT)}")
        for blk in fences:
            if not blk.strip():
                errors.append(f"Bloc Mermaid vide dans {md.relative_to(ROOT)}")

        lines_no_code = "\n".join(strip_code_blocks(strip_html_comments(raw)))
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

    # 7. Active navigation check against docs/SUMMARY.md (commented-out pages excluded intentionally)
    summary_raw = (DOCS / "SUMMARY.md").read_text(encoding="utf-8")
    summary_active = strip_html_comments(summary_raw)
    summary_links = set()
    for is_img, _label, href in link_re.findall(summary_active):
        if not is_img and not href.startswith(("http://", "https://")):
            p = (DOCS / unquote(href.split("#")[0])).resolve()
            summary_links.add(p)

    # Check commented-out sections & BBs are NOT active in summary_links
    commented_slugs = {bb["slug"] for bb in commented_bbs}
    commented_sections = {"service-patterns", "use-cases", "sectoral-implementations", "compliance"}
    expected_deferred: set[Path] = {(DOCS / "SUMMARY.md").resolve()}
    for sec in EIGHT_SECTIONS:
        expected_deferred.add((DOCS / sec / "SUMMARY.md").resolve())
        if sec in commented_sections:
            for p in (DOCS / sec).rglob("*.md"):
                expected_deferred.add(p.resolve())
    for slug in commented_slugs:
        for p in (DOCS / "building-blocks" / slug).rglob("*.md"):
            expected_deferred.add(p.resolve())
            if p.resolve() in summary_links:
                errors.append(f"Brique commentée encore active dans SUMMARY.md : {p.relative_to(DOCS)}")

    orphans = [p for p in all_docs_md if p.resolve() not in summary_links and p.resolve() not in expected_deferred]
    if orphans:
        for o in orphans:
            errors.append(f"Page orpheline non prévue dans docs/SUMMARY.md : {o.relative_to(DOCS)}")

    # 8. Git tracking checks for excluded files
    ls_files = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines()
    for tracked in ls_files:
        if (
            tracked.startswith("_sources/")
            or tracked in {"PROMPT_TOGOSTACK_GitBook.md", "Directive.md"}
            or tracked.endswith(".zip")
        ):
            errors.append(f"Fichier local sensible suivi dans Git : {tracked}")

    if not (ROOT / "LICENSE.txt").is_file():
        errors.append("LICENSE.txt manquant à la racine")
    if not (ROOT / "_reference" / "govstack").is_dir():
        errors.append("_reference/govstack/ manquant")

    print(f"Pages Markdown dans docs/ : {len(all_docs_md)}")
    print(f"Pages actives dans docs/SUMMARY.md : {len(summary_links)}")
    print(f"Pages commentées / manifests : {len(expected_deferred)}")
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
