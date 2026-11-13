#!/usr/bin/env python3
"""Спільне ядро вʼювера менів: синхронізація і перевірка.

Еталон ядра — designer-man (у його viewer/config.json є "sync_targets").
  python3 viewer/sync.py           у designer-man: копіює ядро в sync_targets
  python3 viewer/sync.py --check   будь-де: чи збігається ядро з еталоном (робоче дерево)
  python3 viewer/sync.py --hook    pre-commit: перевіряє лише коміт, що змінює ядро
Формат і правила — viewer/FORMAT.md.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORE = ["viewer/build.py", "viewer/template.html", "viewer/FORMAT.md", "viewer/sync.py", ".githooks/pre-commit"]
EXEC = {"viewer/build.py", "viewer/sync.py", ".githooks/pre-commit"}
REQUIRED = ["name", "sections"]


def config(root: Path) -> dict:
    return json.loads((root / "viewer" / "config.json").read_text(encoding="utf-8"))


def staged(rel: str) -> bytes | None:
    r = subprocess.run(["git", "show", f":{rel}"], cwd=ROOT, capture_output=True)
    return r.stdout if r.returncode == 0 else None


def staged_names() -> set:
    r = subprocess.run(["git", "diff", "--cached", "--name-only"], cwd=ROOT, capture_output=True, text=True)
    return set(r.stdout.split())


def read(path: Path) -> bytes | None:
    return path.read_bytes() if path.exists() else None


def check_config() -> list:
    try:
        cfg = config(ROOT)
    except (OSError, json.JSONDecodeError) as e:
        return [f"viewer/config.json не читається: {e}"]
    return [f"viewer/config.json: немає ключа «{k}»" for k in REQUIRED if k not in cfg]


def master_root(cfg: dict) -> Path | None:
    if cfg.get("sync_targets"):
        return ROOT
    m = cfg.get("core_master")
    return (ROOT / m).resolve() if m else None


def diff_against(other: Path, use_staged: bool) -> list:
    bad = []
    for rel in CORE:
        mine = staged(rel) if use_staged else read(ROOT / rel)
        if mine is None and use_staged:
            mine = read(ROOT / rel)
        if mine != read(other / rel):
            bad.append(rel)
    return bad


def sync(cfg: dict) -> int:
    targets = cfg.get("sync_targets")
    if not targets:
        print("Ядро правлять лише в еталоні (designer-man). Тут — тільки python3 viewer/sync.py --check.")
        return 1
    for t in targets:
        dst = (ROOT / t).resolve()
        if not (dst / "viewer" / "config.json").exists():
            print(f"пропущено {t}: немає viewer/config.json")
            continue
        for rel in CORE:
            (dst / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / rel, dst / rel)
            if rel in EXEC:
                (dst / rel).chmod(0o755)
        print(f"{t}: ядро оновлено. Далі там: python3 viewer/build.py і коміт.")
    return 0


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    cfg = config(ROOT)
    if mode == "":
        return sync(cfg)

    problems = check_config()
    is_master = bool(cfg.get("sync_targets"))
    if mode == "--hook":
        names = staged_names()
        if not names & set(CORE):
            if problems:
                print("\n".join(problems))
            return 1 if problems else 0
    use_staged = mode == "--hook"

    if is_master:
        for t in cfg["sync_targets"]:
            dst = (ROOT / t).resolve()
            if not dst.exists():
                print(f"попередження: {t} не знайдено, перевірку пропущено")
                continue
            bad = diff_against(dst, use_staged)
            if bad:
                problems.append(f"{t}: ядро відстає ({', '.join(bad)}). Запусти python3 viewer/sync.py і закоміть там.")
    else:
        m = master_root(cfg)
        if not m or not m.exists():
            print("попередження: еталон ядра (core_master) не знайдено, перевірку пропущено")
        else:
            bad = diff_against(m, use_staged)
            if bad:
                problems.append(f"ядро відрізняється від еталона {cfg.get('core_master')} ({', '.join(bad)}). "
                                "Правки ядра робляться в designer-man, потім python3 viewer/sync.py.")
    if problems:
        print("Спільне ядро вʼювера:\n- " + "\n- ".join(problems))
        return 1
    if mode == "--check":
        print("Ядро вʼювера збігається з еталоном.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
