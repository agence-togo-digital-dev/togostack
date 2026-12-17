#!/usr/bin/env python3
"""Générateur idempotent des 23 dossiers de briques TOGOSTACK (plan B4 à 13 chapitres).

Préserve tout fichier modifié manuellement (ne réécrit que les fichiers absents
ou portant le marqueur <!-- GENERATED:TEMPLATE --> avec contenu inchangé).
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "scripts" / "building-blocks.json"
TEMPLATES_DIR = ROOT / "_templates" / "building-block"
DOCS_BB_DIR = ROOT / "docs" / "building-blocks"

CHAPTERS = [
    ("01-description.md", "1. Description"),
    ("02-version-history.md", "2. Historique des versions"),
    ("03-terminology.md", "3. Terminologie"),
    ("04-key-functionalities.md", "4. Fonctions clés"),
    ("05-functional-requirements.md", "5. Exigences fonctionnelles"),
    ("06-service-apis.md", "6. Interfaces de service"),
    ("07-agent-interfaces.md", "7. Interfaces pour les agents IA"),
    ("08-cross-cutting-requirements.md", "8. Exigences transversales spécifiques"),
    ("09-data-structures.md", "9. Structures de données"),
    ("10-workflows.md", "10. Enchaînements"),
    ("11-deployment-profiles.md", "11. Variantes par profil de déploiement"),
    ("12-reference-implementation.md", "12. Implémentation de référence"),
    ("13-tests-and-resources.md", "13. Tests et ressources"),
]

MARKER = "<!-- GENERATED:TEMPLATE -->"


def render(template_text: str, bb: dict, chapter_title: str = "") -> str:
    govstack_ref = (
        f"[{bb['govstack_name']}]({bb['govstack_url']})"
        if bb.get("govstack_url")
        else bb.get("govstack_name", "Aucun")
    )
    replacements = {
        "{{NAME}}": bb["name"],
        "{{ID}}": bb["id"],
        "{{GROUP}}": bb["group"],
        "{{AVAILABILITY}}": bb["availability"],
        "{{A3_STATE}}": bb["a3_state"],
        "{{VERSION}}": bb["version"],
        "{{GOVSTACK_REF}}": govstack_ref,
        "{{CHAPTER_TITLE}}": chapter_title,
    }
    out = template_text
    for k, v in replacements.items():
        out = out.replace(k, v)
    return out


def write_if_safe(target: Path, content: str) -> str:
    if not target.exists():
        target.write_text(content, encoding="utf-8")
        return "created"
    existing = target.read_text(encoding="utf-8")
    if existing == content:
        return "unchanged"
    if existing.lstrip().startswith(MARKER):
        target.write_text(content, encoding="utf-8")
        return "updated"
    return "preserved"


def main() -> int:
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    readme_tpl = (TEMPLATES_DIR / "README.md").read_text(encoding="utf-8")
    chapter_tpl = (TEMPLATES_DIR / "chapter.md").read_text(encoding="utf-8")

    stats = {"created": 0, "updated": 0, "unchanged": 0, "preserved": 0}
    for bb in catalog:
        bb_dir = DOCS_BB_DIR / bb["slug"]
        bb_dir.mkdir(parents=True, exist_ok=True)

        readme_content = render(readme_tpl, bb)
        if bb["slug"] == "messaging":
            extra = (
                "\n> **Référence GovStack archivée :** une reprise brute issue du clone amont "
                "est conservée hors publication dans le dépôt (`_reference/govstack/building-blocks/messaging/`), "
                "non validée comme spécification nationale. "
                "Voir aussi [les références externes GovStack](../../architecture/govstack-references.md).\n"
            )
            readme_content = readme_content.replace(
                "[Consulter le catalogue des briques](../README.md)",
                extra.strip() + "\n\n[Consulter le catalogue des briques](../README.md)",
            )
        stats[write_if_safe(bb_dir / "README.md", readme_content)] += 1

        for fname, title in CHAPTERS:
            ch_content = render(chapter_tpl, bb, title)
            stats[write_if_safe(bb_dir / fname, ch_content)] += 1

    print(
        f"Briques: {len(catalog)} | "
        f"created={stats['created']}, updated={stats['updated']}, "
        f"unchanged={stats['unchanged']}, preserved={stats['preserved']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
