---
name: latex
description: How to write, edit, build, debug and review LaTeX (.tex, .bib, .cls, .sty, .latexmkrc) in any project or domain — papers, theses, reports, slides (beamer), CVs, math notes, tables and figures. Use whenever the task involves LaTeX, TeX, pdflatex/xelatex/lualatex/latexmk, BibTeX/biblatex/biber, a LaTeX compile error or log warning, converting to/from LaTeX (pandoc), or fixing table/figure/citation/reference/font/encoding problems — even if the user only says "the PDF won't compile", "fix my bibliography" or "make this a table in the document".
---

# LaTeX, project-agnostic

LaTeX fails in ways that are unlike most languages: errors are reported far from their cause, one mistake cascades into dozens of messages, and a "successful" build can still be wrong (undefined references, overfull boxes, missing glyphs). So the working method matters more than any single command: **discover the project's conventions, make the smallest edit, build with a tool that runs the whole pipeline, and read the log.**

## 1. Orient before editing

Never assume engine, class, bibliography system, or language. Find out:

1. **Root file**: the `.tex` containing `\documentclass` (or a `% !TEX root =` magic comment; `\input`/`\include` children point back to it). Edit children, build the root.
2. **Engine**: first match wins — `% !TEX program = ...` magic comment, `.latexmkrc` (`$pdf_mode`, `$lualatex`…), `Makefile`/CI file/`latexmkrc`, then the preamble (`fontspec`/`unicode-math` ⇒ XeLaTeX or LuaLaTeX; `inputenc`+`fontenc` ⇒ pdfLaTeX). If nothing says, default to **LuaLaTeX** for new documents (Unicode, system fonts, actively developed and the LaTeX team's recommended engine), or pdfLaTeX when the target is a publisher/journal template that mandates it.
3. **Bibliography**: `\usepackage{biblatex}` ⇒ Biber (`\addbibresource`); `\bibliographystyle`+`\bibliography` ⇒ BibTeX. Mixing them up is the #1 cause of "citations show as [?]".
4. **Class/template and language**: a journal/university class dictates margins, fonts, citation style. Don't "improve" what a class or template controls; add to the preamble only what it lacks. Check `babel`/`polyglossia`/`\usepackage[lang]{...}` for language, and keep it.
5. **Existing style**: indentation, macro naming, one-sentence-per-line, label prefixes, custom macros in the preamble or a `.sty`. Match them; reuse existing macros instead of adding parallel ones.
6. **Toolchain present?** `latexmk --version`, `lualatex --version`, `biber --version` (on Windows also check MiKTeX/TeX Live/Tectonic). If nothing is installed, say so; don't fake a build. See `references/toolchain.md` for install and fallback options.

## 2. Build and verify

Prefer `latexmk`: it runs the engine, Biber/BibTeX, makeindex/glossaries, and re-runs until cross-references settle, which is exactly what people forget by hand.

```
latexmk -pdf|-lualatex|-xelatex -interaction=nonstopmode -file-line-error -halt-on-error -synctex=1 "main.tex"
```

- `-file-line-error` puts `file:line:` in messages so they're greppable; `-halt-on-error` stops at the first real error so you fix causes, not cascades. Drop `-halt-on-error` only when you want to see all errors in one pass.
- Use `-outdir=build` (or `$out_dir` in `.latexmkrc`) only if the project already does; changing it breaks relative includes/`\graphicspath`/biber for some setups.
- Never run interactively (a bare `pdflatex` stops at a `?` prompt and hangs the session).
- `scripts/latex_build.py` wraps this: detects root/engine/bib, builds non-interactively, and prints a **condensed diagnosis** (errors with file:line, undefined refs/citations, overfull boxes, missing fonts). Use it (`python "<skill>/scripts/latex_build.py" "main.tex"`) or do the same by hand.
- Clean stale state when behaviour is inexplicable: `latexmk -C` (all generated files) — stale `.aux`/`.bbl`/`.bcf` cause phantom errors. Ask before deleting anything the user may have committed.

**"Done" means**: exit status 0, no `!` errors, no `undefined` references/citations, no `Overfull \hbox` you introduced, no "Missing character", and the page count/rough layout is plausible. Warnings that predate your change can be reported, not silently fixed.

If you cannot build, tell the user, keep edits conservative, and self-review the diff against `references/errors.md` (unbalanced braces/environments, unescaped specials, missing packages).

## 3. Debugging protocol

1. Read the **first** `!` error in the log, not the last. Everything after may be fallout.
2. The `l.<n>` line (or `file:line:`) is where TeX *noticed*, often just after the cause. Look at the line above and at open braces/environments/math mode.
3. Reproduce small: comment out or `\iffalse … \fi` halves of the file (bisect), or write a minimal `.tex` with the class + suspect package.
4. Check for load-order and conflict issues (`hyperref` last-ish, `cleveref` after `hyperref`, `babel` before `csquotes`), and option clashes (`Option clash for package X`: pass options in `\documentclass[...]` or `\PassOptionsToPackage` before the first load).
5. Errors in aux/toc/bbl only: delete generated files and rebuild.

Catalogue of concrete messages → causes → fixes: `references/errors.md`.

## 4. Writing rules that prevent problems

- **Structure**: semantic markup, not manual formatting. `\section`, `\emph`, `\textbf` for strong emphasis, `itemize/enumerate/description`, `\caption` inside float. No `\\` to make paragraphs (blank line instead), no `\vspace` to fake layout, no `\newpage` to dodge float placement, no `\bf`/`\it`/`\tt` (obsolete; use `\textbf{}`/`\textit{}`/`\texttt{}` or `\bfseries`).
- **Special characters**: `# $ % & _ { } ~ ^ \` must be escaped or written via commands (`\#`, `\$`, `\%`, `\&`, `\_`, `\{`, `\}`, `\textasciitilde`, `\textasciicircum`, `\textbackslash`). This is the top source of errors when pasting text, code, data or LLM output. Same for `<`/`>`/`|` in text mode with pdfLaTeX+OT1 (use T1 fontenc).
- **Math**: `$...$` inline, `\[...\]` or `equation`/`align` (amsmath) for display. Never `$$...$$` and never `eqnarray`. Put text in `\text{}`, operators in `\operatorname{}` / `\DeclareMathOperator`. Use `\mathrm` for units only via `siunitx` (`\SI`/`\qty`, `\num`).
- **Cross-references**: `\label` after `\caption` (or after the sectioning command), reference with `\ref`/`\autoref`/`\cref`, and tie with `~` (`Figure~\ref{fig:x}`) so it doesn't break. Use prefixed, stable labels (`fig:`, `tab:`, `sec:`, `eq:`); labels are identifiers, not prose.
- **Citations**: `\cite`/`\parencite`/`\textcite` (biblatex) or `\citep`/`\citet` (natbib) as the project's style dictates. Keys stay stable; escape `&`/`%` in `.bib` fields, protect capitalisation with `{Braces}`, prefer `doi`/`url` fields to hand-typed links. Don't invent references or DOIs; unverified entries must be flagged.
- **Figures/tables**: `\includegraphics` with width relative to `\linewidth`/`\textwidth`, vector (PDF/SVG→PDF) for plots, `[htbp]`/`[tbp]` placement rather than `[H]` unless the project uses `float`. Tables: `booktabs` (`\toprule\midrule\bottomrule`, no vertical rules), `tabularx`/`tabularray`/`p{}` columns for wrapped text, `siunitx` `S` columns for numeric alignment, `\resizebox` only as a last resort (it makes font sizes inconsistent). Long tables: `longtable`/`xltabular`. Generate large tables from data with a script (pandas `to_latex`, etc.) into a separate `.tex` and `\input` it; never hand-retype numbers.
- **Code listings**: `minted` (needs Python/Pygments and `-shell-escape`) or `listings` (no external deps). Prefer `listings` unless the project already uses `minted`. Use `\verb`/`verbatim` only for short literals; they're fragile inside arguments.
- **Links & URLs**: `\url{}`/`\href{}{}` (hyperref), long URLs break with `\usepackage{xurl}`. Load `hyperref` late; `\texorpdfstring{}{}` for math in section titles.
- **Fonts/encoding**: source in UTF-8. pdfLaTeX: `\usepackage[T1]{fontenc}` + a modern font (`lmodern`, `newtx`, `libertinus`…). XeLaTeX/LuaLaTeX: `fontspec` (+ `unicode-math`) and do **not** load `inputenc`/`fontenc`. "Missing character" means the font lacks the glyph: change the font, don't delete the character.
- **Language**: `babel` (pdfLaTeX/LuaLaTeX) or `polyglossia` (XeLaTeX) with the correct language, plus `csquotes` (`\enquote{}`) for quotes; this also drives hyphenation, `\today`, caption names ("Figura", "Tabela"…), and citation style languages.
- **Layout tuning**: `geometry` for margins, `microtype` for typography, `setspace`/`\onehalfspacing` for spacing, `titlesec`/`enumitem`/`caption`/`subcaption` (not the obsolete `subfigure`/`subfig`). Skip a package if the class already provides the feature.
- **Portability**: relative paths, forward slashes even on Windows, no absolute paths in the `.tex`, `\graphicspath{{figures/}}`, file names without spaces/accents where you control them. Quote paths on the command line.
- **Custom macros**: `\newcommand`/`\NewDocumentCommand` (xparse, built into recent kernels) — never `\def` for user-facing macros; `\providecommand` when unsure a name is free; `\renewcommand` only deliberately. Group all in one preamble region or `.sty`.
- **Source hygiene**: one sentence per line (clean diffs), comments with `%`, and a trailing `%` to avoid unwanted spaces in macros/`\input` glue. Keep the preamble minimal: every package is a compatibility risk and a compile-time cost; remove ones you no longer use.
- **Draft vs. final**: `draft` option shows overfull boxes as black bars; `\listfiles` at the end prints package versions to help reproduce bugs.

## 5. Editing existing documents

- Minimal diffs: change what was asked; don't reformat, reorder, or "modernise" untouched parts. Suggest cleanups separately.
- Before adding a package, grep the preamble for something that already does the job. If you add one, confirm it's installed (or would auto-install) in the user's distribution.
- Keep content, numbers, and citations faithful: when converting from another format (Markdown, Word, notebooks, CSV), preserve text exactly and escape it; don't paraphrase unless asked.
- After edits that touch labels, citations, or the bibliography, rebuild the whole pipeline (latexmk) — a single engine run leaves `??`.
- For `.bib` edits: keep entry-key stability, consistent field style (all `author = {A and B}`), correct entry type (`@article`, `@inproceedings`, `@book`, `@online`/`@misc` for web), and `year`/`date`, `doi`/`url`; run `biber --tool --validate-datamodel` if available.

## 6. Converting, generating, previewing

- **pandoc** (Markdown → LaTeX/PDF): `pandoc in.md -o out.pdf --pdf-engine=lualatex` (or `-s -o out.tex` to inspect). Use a template/metadata for class, language, geometry; raw LaTeX passes through in Markdown.
- **From code/notebooks**: generate `.tex` fragments, don't paste output; `nbconvert --to latex` needs pandoc plus the same packages.
- **Preview**: check the PDF visually if you can (convert a page with `pdftoppm -r 80 -png -f N -l N file.pdf out`, then read the image). Layout bugs (overlapping figures, empty pages, wrong table width) don't show in logs.
- **Slides**: beamer (`\begin{frame}`; fragile content needs `[fragile]`), or `tikz`/`pgfplots` for diagrams and plots. Keep TikZ in `standalone` files when reused.

## 7. What to tell the user

Report: which engine/bib tool you used, whether the build is clean, remaining warnings that pre-existed, and anything you couldn't verify (no TeX installed, package unavailable, references unchecked). Don't claim a document "compiles" unless you ran it.

## Reference files (read when needed)

- `references/errors.md` — error/warning message → cause → fix; log-reading tips; Overfull/Underfull handling.
- `references/packages-and-idioms.md` — obsolete → modern replacements (l2tabu), package selection and load order, tables/figures/math/bibliography recipes, biblatex/natbib cheat sheet, minimal templates.
- `references/toolchain.md` — installing/choosing TeX Live/MiKTeX/Tectonic, latexmk/`.latexmkrc` recipes, engine selection matrix, Windows/PowerShell notes, CI, editor setup, linting/formatting (chktex, latexindent), shell-escape safety.
