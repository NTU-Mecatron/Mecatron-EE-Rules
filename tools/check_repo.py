#!/usr/bin/env python3
"""Mecatron EE rules checker. Run from the root of an EE repo:

    python -I check_repo.py [--root .] [--mode fail|warn]

Checks only what can be checked mechanically (see rules/README.md for the full rules):
  layout   every .kicad_pro lives directly in HDK/<Name>-v<N|X>/ (no spaces)
  library  no references to the retired `scottcjx-*` libraries
  parts    BOM footprints are not smaller than 0603 (0402/0201/01005 banned)
  review   each project folder has review/ with schematic PDF, PCB PDF, renders, BOM
Exit code 1 if any FAIL (mode=fail) was found. Pure stdlib.
"""
import argparse, re, sys
from pathlib import Path

PROJ = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]*-(v\d+|vX)$")
SMALL = re.compile(r"(?<!\d)(0201|0402|01005)(?!\d)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--mode", choices=("fail", "warn"), default="fail")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    res = []  # (level, rule, msg)

    def bad(rule, msg): res.append(("FAIL", rule, msg))
    def info(rule, msg): res.append(("INFO", rule, msg))

    hdk = root / "HDK"
    pros = [p for p in root.rglob("*.kicad_pro") if ".git" not in p.parts and "archive" not in p.parts]
    if not pros:
        info("layout", "no .kicad_pro found; nothing to check")
    for p in pros:
        rel = p.relative_to(root)
        proj = p.parent
        if hdk not in proj.parents and proj != hdk:
            bad("layout", f"{rel}: KiCad project is outside HDK/")
            continue
        if proj.parent != hdk:
            bad("layout", f"{rel}: project folder must be directly under HDK/ (HDK/<Name>-vX/)")
        if not PROJ.match(proj.name):
            bad("layout", f"{proj.relative_to(root)}: folder must match <Name>-v<N> or <Name>-vX with no spaces")
        if p.stem.replace(" ", "") != p.stem:
            bad("layout", f"{rel}: spaces in project file name")

        # library
        mec = old = 0
        for f in list(proj.rglob("*.kicad_sch")) + list(proj.rglob("*.kicad_pcb")):
            t = f.read_text(encoding="utf-8", errors="replace")
            mec += len(re.findall(r"mecatron-lib:|mecatron-common", t))
            if "scottcjx" in t:
                bad("library", f"{f.relative_to(root)}: references retired scottcjx-* library")
                old += 1
        info("library", f"{proj.name}: {mec} Mecatron library reference(s)")

        # parts
        for b in proj.rglob("*.csv"):
            if re.search(r"bom", b.name, re.I):
                for i, line in enumerate(b.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                    if SMALL.search(line):
                        bad("parts", f"{b.relative_to(root)}:{i}: package smaller than 0603")

        # review package
        rv = proj / "review"
        need = {"schematic PDF": "schematic*.pdf", "PCB PDF": "pcb*.pdf", "BOM": "bom*.csv"}
        if not rv.is_dir():
            bad("review", f"{proj.relative_to(root)}: missing review/ folder")
        else:
            for label, pat in need.items():
                if not list(rv.glob(pat)):
                    bad("review", f"{rv.relative_to(root)}: missing {label} ({pat})")
            if not any(f for e in ("png", "jpg", "jpeg") for f in rv.glob(f"render*.{e}")):
                bad("review", f"{rv.relative_to(root)}: missing PCB renders (render*.png|jpg)")

    fails = 0
    for lvl, rule, msg in res:
        print(f"{lvl:4} [{rule}] {msg}")
        fails += lvl == "FAIL"
    print(f"{fails} failure(s)")
    sys.exit(1 if fails and a.mode == "fail" else 0)


if __name__ == "__main__":
    main()
