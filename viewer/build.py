#!/usr/bin/env python3
"""Builds viewer/index.html from the markdown knowledge base (the shared viewer core of the men).

Run from the repository root:  python3 viewer/build.py [--public]
No dependencies. The data is embedded in the HTML, so the file opens directly (file://).

The core is the same in designer-man, frontender-man and career-man; the only differences are viewer/config.json
and the optional extension viewer/extension.py + viewer/extension.html.
Format: viewer/FORMAT.md. Edit the core only in designer-man, then run python3 viewer/sync.py.
"""
import argparse
import importlib.util
import json
import re
from datetime import datetime
from pathlib import Path

VIEWER = Path(__file__).resolve().parent
ROOT = VIEWER.parent
KNOW = ROOT / "knowledge"
TEMPLATE = VIEWER / "template.html"
CONFIG = VIEWER / "config.json"

FIELD = {
    "id": re.compile(r"\*\*id:\*\*\s*([\w.-]+)"),
    "level": re.compile(r"\*\*рівень:\*\*\s*([ABC])"),
    "status": re.compile(r"\*\*статус:\*\*\s*(active|watch|deprecated)"),
    "verified": re.compile(r"\*\*звірено:\*\*\s*(так|ні)"),
    "myth": re.compile(r"\*\*тип:\*\*\s*(міф)"),
    "kind": re.compile(r"\*\*тип:\*\*\s*(поріг|ремесло)"),
    "severity": re.compile(r"\*\*серйозність:\*\*\s*(critical|major|minor|polish)"),
    "checked": re.compile(r"(?:перевірено|додано / перевірено):\*\*\s*(?:[\d-]+\s*/\s*)?(\d{4}-\d{2}-\d{2})"),
}
RULE = re.compile(r"\*\*Правило\.\*\*\s*(.+)")
# Metadata lines ("- **id:** …", "- **рівень:** …") are shown separately, so they are removed from the body
META_LINE = re.compile(r"^- \*\*(id|рівень|статус|додано / перевірено|перевірено|джерела|походження|звірено|тип|категорія):\*\*.*$", re.M)
SOURCES = re.compile(r"^- \*\*(?:джерела|походження):\*\*\s*(.+)$", re.M)


def strip_md(s: str) -> str:
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return re.sub(r"[*_`]", "", s).strip()


def parse_principles(path: Path, kind: str = "topic") -> dict:
    text = path.read_text(encoding="utf-8")
    slug = path.stem
    title_m = re.match(r"#\s+(.+)", text)
    parts = re.split(r"^### ", text, flags=re.M)
    head = parts[0]
    intro = re.sub(r"^#\s+.+\n", "", head, count=1)
    intro = re.sub(r"<!--.*?-->", "", intro, flags=re.S)

    entries, group = [], None
    # "## Group" headings sit at the end of the previous block, so we track them as we go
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
            "kind": f["kind"],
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
        "kind": kind,
        "intro_md": intro.strip(),
        "entries": entries,
    }


def doc(path: Path, slug: str, title: str) -> dict:
    return {"slug": slug, "title": title, "md": path.read_text(encoding="utf-8") if path.exists() else ""}


def section_topics(sec: dict) -> list:
    """Topics of one sidebar section. A section = a folder in knowledge/ + kind; see FORMAT.md."""
    folder = KNOW / sec["dir"]
    have = {p.stem: p for p in folder.glob("*.md") if sec.get("readme") or p.name != "README.md"} if folder.exists() else {}
    kind, out = sec["kind"], []
    if "slugs" in sec:  # only these files, in this order (for example, the foundation)
        return [parse_principles(have[s], kind) for s in sec["slugs"] if s in have]
    skip = set(sec.get("exclude", []))
    for s, title in sec.get("order", {}).items():  # fixed order; a missing file leaves an empty slot
        out.append(parse_principles(have[s], kind) if s in have else
                   {"slug": s, "title": title, "kind": kind, "intro_md": "", "entries": []})
        skip.add(s)
    first, last = sec.get("first", []), sec.get("last", [])
    rest = sorted((s for s in have if s not in skip), key=lambda s: (s not in first, s in last, s))
    return out + [parse_principles(have[s], kind) for s in rest]


def load_inbox(cfg: dict) -> tuple:
    """Inbox: knowledge/inbox/*.md or date subfolders. Returns (digests, topics for search)."""
    icfg = cfg.get("inbox", {})
    heading = icfg.get("summary_heading")
    base = KNOW / "inbox"
    inbox, searchable = [], []
    files = sorted(base.rglob("*.md"), key=lambda p: str(p.relative_to(base)), reverse=True) if base.exists() else []
    for p in files:
        rel = p.relative_to(base).with_suffix("")
        key = "--".join(rel.parts)
        text = p.read_text(encoding="utf-8")
        note = ""
        if heading:
            m = re.search(r"^## " + re.escape(heading) + r"\s*\n+([^\n]+)", text, flags=re.M)
            note = strip_md(m.group(1)) if m else ""
        if not note:
            note = next((strip_md(l.lstrip("> ")) for l in text.splitlines() if l.strip() and not l.startswith("#")), "")
        inbox.append({"date": key, "title": " · ".join(rel.parts), "note": note, "md": text})
        if icfg.get("searchable"):
            t = parse_principles(p, "inbox")
            t["slug"], t["title"] = "inbox-" + key, " · ".join(rel.parts)
            for e in t["entries"]:
                e["id"] = "i-" + e["id"]
            if t["entries"]:
                searchable.append(t)
    return inbox, searchable


def load_extension():
    path = VIEWER / "extension.py"
    if not path.exists():
        return None
    spec = importlib.util.spec_from_file_location("viewer_extension", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main() -> None:
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    ap = argparse.ArgumentParser(description=f"Builds the {cfg['name']} viewer")
    ap.add_argument("--public", action="store_true", help="public build: no reviews and no private data")
    ap.add_argument("--public-only", action="store_true", help="same as --public (compatibility)")
    ap.add_argument("--out", type=Path, default=None, help="where to write the HTML")
    args = ap.parse_args()
    public = args.public or args.public_only
    out = args.out or VIEWER / (cfg.get("public_out") if public and cfg.get("public_out") else "index.html")

    topics = []
    for sec in cfg["sections"]:
        topics += section_topics(sec)
    inbox, searchable = load_inbox(cfg)
    topics += searchable

    reviews = []
    for p in ([] if public else sorted((ROOT / "reviews").glob("*/review.json"), reverse=True)):
        r = json.loads(p.read_text(encoding="utf-8"))
        r["base"] = f"../reviews/{p.parent.name}/"
        reviews.append(r)

    docs = [doc(ROOT / d["path"], d["slug"], d["title"]) for d in cfg.get("docs", [])]
    if not public:
        docs = [doc(ROOT / d["path"], d["slug"], d["title"]) for d in cfg.get("private_docs", [])] + docs

    client = {k: v for k, v in cfg.items() if k not in ("docs", "private_docs", "sync_targets", "core_master")}
    data = {"built": datetime.now().strftime("%Y-%m-%d %H:%M"), "config": client, "topics": topics,
            "inbox": inbox, "docs": docs, "reviews": reviews, "public": public}

    ext = load_extension()
    if ext and hasattr(ext, "extend"):
        ext.extend(data, {"root": ROOT, "know": KNOW, "public": public, "parse": parse_principles, "doc": doc, "strip_md": strip_md})
    ext_html = (VIEWER / "extension.html").read_text(encoding="utf-8") if (VIEWER / "extension.html").exists() else ""
    ext_css = "\n".join(re.findall(r"^<style>\n?(.*?)^</style>", ext_html, flags=re.S | re.M))
    ext_js = "\n".join(re.findall(r"^<script>\n?(.*?)^</script>", ext_html, flags=re.S | re.M))

    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    name = cfg["name"]
    html = (TEMPLATE.read_text(encoding="utf-8")
            .replace("/*__DATA__*/null", payload)
            .replace("/*__EXT_CSS__*/", ext_css)
            .replace("/*__EXT_JS__*/", ext_js)
            .replace("__NAME__", name))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")

    n = sum(len(t["entries"]) for t in topics)
    print(f"{out.relative_to(ROOT) if out.is_relative_to(ROOT) else out} — topics: {len(topics)}, entries: {n}, digests: {len(inbox)}, reviews: {len(reviews)}")


if __name__ == "__main__":
    main()
