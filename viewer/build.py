#!/usr/bin/env python3
"""Збирає viewer/index.html з markdown-бази знань.

Запуск з кореня репозиторію:  python3 viewer/build.py
Без залежностей. Дані вбудовуються в HTML, тож файл відкривається напряму (file://).
"""
import argparse
import json
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KNOW = ROOT / "knowledge"
TEMPLATE = Path(__file__).with_name("template.html")
OUT = Path(__file__).with_name("index.html")

FOUNDATION = ["browser-model", "css-cascade", "js-runtime"]

FIELD = {
    "id": re.compile(r"\*\*id:\*\*\s*([\w.-]+)"),
    "level": re.compile(r"\*\*рівень:\*\*\s*([ABC])"),
    "status": re.compile(r"\*\*статус:\*\*\s*(active|watch|deprecated)"),
    "verified": re.compile(r"\*\*звірено:\*\*\s*(так|ні)"),
    "myth": re.compile(r"\*\*тип:\*\*\s*(міф)"),
    "severity": re.compile(r"\*\*серйозність:\*\*\s*(critical|major|minor|polish)"),
    "checked": re.compile(r"(?:перевірено|додано / перевірено):\*\*\s*(?:[\d-]+\s*/\s*)?(\d{4}-\d{2}-\d{2})"),
}
RULE = re.compile(r"\*\*Правило\.\*\*\s*(.+)")
# Рядки метаданих («- **id:** …», «- **рівень:** …») — показуємо окремо, тож прибираємо з тіла
META_LINE = re.compile(r"^- \*\*(id|рівень|статус|додано / перевірено|перевірено|джерела|походження|звірено|тип|категорія):\*\*.*$", re.M)
SOURCES = re.compile(r"^- \*\*(?:джерела|походження):\*\*\s*(.+)$", re.M)


def strip_md(s: str) -> str:
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return re.sub(r"[*_`]", "", s).strip()


def parse_principles(path: Path, kind: str = None) -> dict:
    text = path.read_text(encoding="utf-8")
    slug = path.stem
    title_m = re.match(r"#\s+(.+)", text)
    parts = re.split(r"^### ", text, flags=re.M)
    head = parts[0]
    intro = re.sub(r"^#\s+.+\n", "", head, count=1)
    intro = re.sub(r"<!--.*?-->", "", intro, flags=re.S)

    entries, group = [], None
    # Заголовки «## Група» стоять у кінці попереднього блоку — відстежуємо їх по ходу
    group_in_head = re.findall(r"^## (.+)$", head, flags=re.M)
    if group_in_head:
        group = group_in_head[-1].strip()
        intro = intro[: intro.rfind("## " + group_in_head[-1])]

    for chunk in parts[1:]:
        lines = chunk.split("\n", 1)
        title = lines[0].strip()
        body = lines[1] if len(lines) > 1 else ""
        next_groups = re.findall(r"^## (.+)$", body, flags=re.M)
        own_body = re.split(r"^## .+$", body, flags=re.M)[0]
        own_body = re.sub(r"\n-{3,}\s*$", "", own_body.rstrip()).rstrip()
        own_body = re.sub(r"\n---\s*\n", "\n", own_body)

        f = {k: (rx.search(own_body).group(1) if rx.search(own_body) else None) for k, rx in FIELD.items()}
        rule = RULE.search(own_body)
        src = SOURCES.findall(own_body)
        entries.append({
            "id": f["id"] or f"{slug}-{len(entries)+1:03d}",
            "title": title,
            "level": f["level"],
            "status": f["status"] or "active",
            "checked": f["checked"],
            "severity": f["severity"],
            "unverified": f["verified"] == "ні",
            "myth": bool(f["myth"]),
            "group": group,
            "summary": strip_md(rule.group(1)) if rule else "",
            "sources_md": " · ".join(src),
            "body_md": META_LINE.sub("", own_body).strip(),
        })
        if next_groups:
            group = next_groups[-1].strip()

    return {
        "slug": slug,
        "title": title_m.group(1).strip() if title_m else slug,
        "kind": kind or ("foundation" if slug in FOUNDATION else "topic"),
        "intro_md": intro.strip(),
        "entries": entries,
    }


def doc(path: Path, slug: str, title: str) -> dict:
    return {"slug": slug, "title": title, "md": path.read_text(encoding="utf-8") if path.exists() else ""}


def main() -> None:
    ap = argparse.ArgumentParser(description="Збирає вʼювер бази знань")
    ap.add_argument("--public", action="store_true", help="без ревʼю (для публічного деплою)")
    ap.add_argument("--out", type=Path, default=OUT, help="куди писати index.html")
    args = ap.parse_args()

    topics = [parse_principles(p) for p in sorted((KNOW / "principles").glob("*.md"))]
    topics += [parse_principles(p, "topic") for p in sorted((KNOW / "references").glob("*.md")) if p.name != "README.md"]
    order = {s: i for i, s in enumerate(FOUNDATION)}
    topics.sort(key=lambda t: (t["kind"] != "foundation", order.get(t["slug"], 99), t["slug"]))
    topics += [parse_principles(p, "checks") for p in sorted((KNOW / "checks").glob("*.md"))]

    reviews = []
    for p in ([] if args.public else sorted((ROOT / "reviews").glob("*/review.json"), reverse=True)):
        r = json.loads(p.read_text(encoding="utf-8"))
        r["base"] = f"../reviews/{p.parent.name}/"
        reviews.append(r)

    inbox = [
        {"date": p.stem, "md": p.read_text(encoding="utf-8")}
        for p in sorted((KNOW / "inbox").glob("*.md"), reverse=True)
    ]
    docs = [
        doc(KNOW / "sources" / "sources.md", "sources", "Джерела"),
        doc(KNOW / "CURATION_LOG.md", "curation", "Журнал курації"),
        doc(ROOT / "ROADMAP.md", "roadmap", "Roadmap"),
        doc(ROOT / "README.md", "about", "Про проєкт"),
    ]
    data = {"built": datetime.now().strftime("%Y-%m-%d %H:%M"), "topics": topics, "inbox": inbox, "docs": docs, "reviews": reviews, "public": args.public}
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = TEMPLATE.read_text(encoding="utf-8").replace("/*__DATA__*/null", payload)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(html, encoding="utf-8")

    n = sum(len(t["entries"]) for t in topics)
    print(f"{args.out.relative_to(ROOT) if args.out.is_relative_to(ROOT) else args.out} — тем: {len(topics)}, записів: {n}, дайджестів: {len(inbox)}, ревʼю: {len(reviews)}")


if __name__ == "__main__":
    main()
