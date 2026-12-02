#!/usr/bin/env python3
"""Build a LaTeX document non-interactively and print a condensed diagnosis.

Usage:
    python latex_build.py "main.tex" [--engine lualatex|xelatex|pdflatex] [--shell-escape]
                                     [--keep-going] [--parse-only]

Engine detection: --engine, then '% !TEX program' magic comment, then a
.latexmkrc next to the file, then preamble hints (fontspec/unicode-math ->
lualatex), else pdflatex. --parse-only skips the build and only reads the
existing .log. Only the Python standard library is used.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ENGINE_FLAG = {"pdflatex": "-pdf", "lualatex": "-lualatex", "xelatex": "-xelatex"}


def detect_engine(tex: Path) -> str:
    text = tex.read_text(encoding="utf-8", errors="replace")
    head = "\n".join(text.splitlines()[:20])
    m = re.search(r"%\s*!TEX\s+(?:TS-)?program\s*=\s*(\w+)", head, re.I)
    if m and m.group(1).lower() in ENGINE_FLAG:
        return m.group(1).lower()
    rc = tex.parent / ".latexmkrc"
    if not rc.exists():
        rc = tex.parent / "latexmkrc"
    if rc.exists():
        return "rc"  # let latexmk honour the project's own config
    if re.search(r"\\(?:usepackage|RequirePackage)(?:\[[^\]]*\])?\{(?:fontspec|unicode-math)\}", text):
        return "lualatex"
    return "pdflatex"


def parse_log(log: Path):
    """Return dict of categorised findings from a TeX log."""
    if not log.exists():
        return None
    raw = log.read_text(encoding="utf-8", errors="replace").splitlines()
    out = {"errors": [], "undefined": [], "overfull": [], "missing_char": [], "other": []}
    i = 0
    while i < len(raw):
        line = raw[i]
        if re.match(r"^(?:\./|[A-Za-z]:)?[^\s:]+:\d+: ", line) or line.startswith("! "):
            ctx = " | ".join(x.strip() for x in raw[i:i + 3] if x.strip())
            out["errors"].append(ctx[:300])
        elif re.search(r"(Reference|Citation) `?'?.+?'? on page \d+ undefined", line) \
                or "There were undefined" in line:
            out["undefined"].append(line.strip()[:200])
        elif line.startswith("Overfull \\hbox"):
            m = re.match(r"Overfull \\hbox \(([\d.]+)pt too wide\).*?(?:at lines? (\d+))?", line)
            width = float(m.group(1)) if m else 0
            if width >= 2:  # ignore imperceptible boxes
                out["overfull"].append(line.strip()[:200])
        elif line.startswith("Missing character:"):
            out["missing_char"].append(line.strip()[:200])
        elif re.search(r"(Package|Class) \S+ Warning:", line) and "Rerun" not in line:
            out["other"].append(line.strip()[:200])
        i += 1
    return out


def dedupe(items):
    seen, res = set(), []
    for x in items:
        if x not in seen:
            seen.add(x)
            res.append(x)
    return res


def report(findings):
    if findings is None:
        print("No .log found.")
        return 1
    bad = 0
    labels = [("errors", "ERRORS"), ("undefined", "UNDEFINED REFS/CITATIONS"),
              ("missing_char", "MISSING GLYPHS"), ("overfull", "OVERFULL BOXES (>=2pt)"),
              ("other", "PACKAGE/CLASS WARNINGS")]
    for key, title in labels:
        items = dedupe(findings[key])
        if items:
            print(f"\n== {title} ({len(items)}) ==")
            for it in items[:15]:
                print(" -", it)
            if len(items) > 15:
                print(f"   ... {len(items) - 15} more")
            if key in ("errors", "undefined", "missing_char"):
                bad += len(items)
    if not bad:
        print("\nLog clean: no errors, undefined references, or missing glyphs.")
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tex")
    ap.add_argument("--engine", choices=list(ENGINE_FLAG))
    ap.add_argument("--shell-escape", action="store_true")
    ap.add_argument("--keep-going", action="store_true", help="do not halt on first error")
    ap.add_argument("--parse-only", action="store_true")
    a = ap.parse_args()

    tex = Path(a.tex).resolve()
    if not tex.exists():
        sys.exit(f"File not found: {tex}")
    log = tex.with_suffix(".log")

    if not a.parse_only:
        if not shutil.which("latexmk"):
            sys.exit("latexmk not found on PATH. Install TeX Live/MiKTeX (see references/toolchain.md); "
                     "no build was performed.")
        engine = a.engine or detect_engine(tex)
        cmd = ["latexmk"]
        if engine in ENGINE_FLAG:
            cmd.append(ENGINE_FLAG[engine])
        cmd += ["-interaction=nonstopmode", "-file-line-error", "-synctex=1"]
        if not a.keep_going:
            cmd.append("-halt-on-error")
        if a.shell_escape:
            cmd.append("-shell-escape")
        cmd.append(tex.name)
        print("Running:", " ".join(cmd), f"(cwd={tex.parent})")
        proc = subprocess.run(cmd, cwd=tex.parent, capture_output=True, text=True,
                              encoding="utf-8", errors="replace")
        print(f"latexmk exit code: {proc.returncode}")
        if proc.returncode and not log.exists():
            print(proc.stdout[-1500:], proc.stderr[-1500:])

    sys.exit(report(parse_log(log)))


if __name__ == "__main__":
    main()
