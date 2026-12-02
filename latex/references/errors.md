# LaTeX errors and warnings: cause → fix

Contents: reading logs · errors (`!`) · warnings · bibliography · glossary/index · Overfull/Underfull · encoding/fonts · quick triage order

## Reading logs
- File: `<root>.log`. Real errors begin with `!`; with `-file-line-error` they look like `./main.tex:42: Undefined control sequence.`
- The line after the error shows `l.42 …text before the break` then the rest of the line. TeX stopped *at the break*; the culprit is at or before it.
- `(./file.tex` / `)` in the log mark file open/close — to know which file an error belongs to, count parentheses backwards (or use `-file-line-error`, which avoids this).
- Fix the first error first. Rebuild. Repeat. Later errors are usually fallout ("Runaway argument", "File ended while scanning").
- Grep helpers (PowerShell/bash): `grep -nE "^!|Warning|Overfull|Underfull|undefined|Missing" main.log`, or `Select-String -Path "main.log" -Pattern '^!|Warning|Overfull|Undefined'`.
- Extra detail: `\errorcontextlines=10` in the preamble; `\tracingonline1` when debugging macros; `\listfiles` to print loaded package versions.

## Errors (build stops or output is broken)

| Message | Typical cause | Fix |
|---|---|---|
| `Undefined control sequence` | Typo; package not loaded; command from another engine/package; fragile command in `\section{}`/`\caption{}` moved to TOC; command used before its definition | Fix spelling, `\usepackage{…}`, define before use, `\protect` or `\texorpdfstring`; the log line shows the unknown `\cs` |
| `LaTeX Error: File 'x.sty' not found` | Package not installed | MiKTeX: install on demand or `mpm --install=x`; TeX Live: `tlmgr install <pkg>` (find owner: `tlmgr search --file x.sty`) |
| `LaTeX Error: File 'img' not found` / `Unknown graphics extension` | Wrong path/extension; path with spaces; engine doesn't support format (pdfLaTeX: no `.eps` without `epstopdf`; no `.svg` without `svg` package + Inkscape) | Correct `\graphicspath`, drop or fix extension, convert to PDF/PNG |
| `Missing $ inserted` | `_` `^` or math command used in text mode; a `$` unbalanced | Wrap in `$…$` or escape `\_`; count `$` |
| `Extra }, or forgotten $` / `Missing } inserted` | Brace or math delimiter mismatch | Match braces; use editor bracket matching or bisect |
| `Runaway argument?` / `Paragraph ended before \x was complete` | Missing `}` or a blank line inside a macro argument that doesn't allow `\par` | Close brace; remove blank line or use `\long` macro |
| `File ended while scanning use of \x` | Unclosed `{` or environment; `\end{document}` never reached | Find the unclosed group (bisect) |
| `\begin{x} on input line N ended by \end{y}` | Mismatched/misnested environments | Fix nesting |
| `Environment x undefined` | Package missing or typo | Load package; correct name |
| `Something's wrong--perhaps a missing \item` | List with no `\item`, or text/`\\` before first `\item`, or empty list | Add `\item`; put content inside items |
| `Misplaced alignment tab character &` | `&` outside a table/align, or literal `&` in text | `\&` or place in tabular |
| `Misplaced \noalign` / `Misplaced \omit` | `\hline`/`\midrule` after a `\\` at wrong place, or `\\` right before `\end{tabular}` followed by a rule; `\multicolumn` misuse | Remove stray `\\`; keep rules after row terminator |
| `Extra alignment tab has been changed to \cr` | More `&` in a row than columns in the preamble | Fix column spec or `&` count |
| `Not in outer par mode` | Float (`figure`/`table`) inside a minipage/box/`multicols` | Use `\captionof` (caption/capt-of) with `\centering` and no float |
| `Float(s) lost` / `Too many unprocessed floats` | Floats piling up (many figures, `\clearpage` missing, `[h]`-only) | Use `[tbp]`, `\clearpage`, or `placeins` (`\FloatBarrier`) |
| `Command \x already defined` | `\newcommand` on an existing name | Choose another name, `\providecommand`, or deliberate `\renewcommand` |
| `Option clash for package x` | Package loaded twice with different options (often via a class or another package) | `\PassOptionsToPackage{opts}{x}` before `\documentclass`, or pass at first load |
| `Can be used only in preamble` | `\usepackage`, `\documentclass`-level commands after `\begin{document}` | Move to preamble |
| `Command … invalid in math mode` | Text command (e.g. `\textbf`, accents `\'e`, `\c`) inside math | `\text{}`/`\mathbf{}` or move out |
| `Bad math environment delimiter` | `\[` inside math, or `\(` nested | Remove nesting |
| `Double subscript` / `Double superscript` | `a_i_j` or prime + sup | `a_{i_j}`, `x'^{2}` → `x'{}^{2}` |
| `Text line contains an invalid character` | Binary/wrong-encoding char, or non-UTF-8 file with pdfLaTeX | Save as UTF-8, or fix the character |
| `Package inputenc Error: Unicode character X not set up` | pdfLaTeX lacks a definition for that char | `\DeclareUnicodeCharacter`, use a font/package, or switch to LuaLaTeX/XeLaTeX |
| `Package fontspec Error: … cannot be found` / `The font "X" cannot be found` | Font not installed / wrong name | Install font or use a font shipped with TeX (`Libertinus`, `Latin Modern`, `TeX Gyre …`) |
| `LaTeX Error: Too many math alphabets used in version normal` | Too many `\mathcal/\mathbb/…` families in pdfLaTeX | `\DeclareSymbolFont` restructuring or use unicode-math with Lua/XeLaTeX |
| `TeX capacity exceeded, sorry [main memory / input stack size…]` | Infinite recursion (a macro calling itself), huge pgfplots/tikz externalization | Find the recursion; `\pgfplotsset{…}` decimate/`raw gnuplot`; use LuaLaTeX (dynamic memory) |
| `Dimension too large` / `Arithmetic overflow` | tikz/pgfplots coordinate too big, or inverted `\vspace` math | Scale data; use `fpu` library in pgfplots |
| `Emergency stop … no legal \end found` / `*` prompt | Non-interactive run reached EOF at a prompt | Missing `\end{document}`; always run with `-interaction=nonstopmode` |
| `\usepackage{minted}`: `You must invoke LaTeX with the -shell-escape flag` | minted (or `svg`, `gnuplottex`) needs external process | Add `-shell-escape` (see safety note in `toolchain.md`) or switch to `listings` |
| `Package pdftex.def Error: … PNG/JPG image cannot be read` / `bounding box` | Corrupt/CMYK/interlaced image | Re-export (e.g. `magick in.png out.png`) |
| `LaTeX Error: Unicode character … (U+…)` under LuaLaTeX/XeLaTeX | Glyph missing in selected font | `\setmainfont{…}` with coverage, or fallback font via `\directlua`/`\newfontfamily` |
| `hyperref: Token not allowed in a PDF string` (warning) | Math or macro in a section title/bookmark | `\texorpdfstring{$x$}{x}` |
| `pdfTeX error: (file x.pdf): PDF inclusion: found PDF version 1.7, but at most 1.5 allowed` | Newer PDF included | `\pdfminorversion=7` before `\documentclass` (pdfLaTeX) or re-save the figure |
| `Encoding scheme 'X' unknown` / `OT1`/`T1` font-shape errors | Missing `fontenc` or font package not installed | `\usepackage[T1]{fontenc}`; install cm-super/lm |

## Warnings that matter

| Warning | Meaning / fix |
|---|---|
| `Reference 'x' on page N undefined` / `There were undefined references` | Label missing/misspelled or only one pass ran. Run latexmk; check `\label` placement (after `\caption`). |
| `Citation 'key' on page N undefined` / `[?]` | Key not in `.bib`, wrong bib tool (Biber vs BibTeX), or bibliography pass didn't run. Check `.blg` (bibtex) / `.blg` from biber for the real message. |
| `Label 'x' multiply defined` | Duplicate `\label`. Rename. |
| `Rerun to get cross-references right` | Just another pass (latexmk handles it); if it never converges, a label moves between passes (rare oscillation, e.g., in captions/TOC). |
| `Package biblatex Warning: Please (re)run Biber on the file` | Run Biber; if you use BibTeX-style `\bibliography`, you are on the wrong system. |
| `Package biblatex Warning: … 'backend' … bibtex` / `Please rerun LaTeX` | Backend mismatch: `backend=biber` (default) needs Biber, not BibTeX. |
| `Font shape … not available … substituted` | Requested weight/shape doesn't exist (e.g., bold small caps). Choose another shape or font. |
| `Missing character: There is no X in font Y!` | Glyph absent → wrong font/encoding (see encoding section). Output has a hole. |
| `Underfull \vbox (badness 10000)` | Page/column can't fill vertically (floats, headings). Usually cosmetic; try `\raggedbottom` or different float placement. |
| `Marginpar on page N moved` | Too many margin notes. |
| `Token not allowed in a PDF string` | See hyperref row above. |
| `No file main.bbl` / `No file main.toc` | First run; harmless before a second pass, real if it persists (bib tool didn't run). |
| `LaTeX Font Warning: Some font shapes were not available, defaults substituted` | Often `\textsc` + bold in a font family; verify appearance. |
| `Package hyperref Warning: Rerunfilecheck` | File changed between runs; rerun. |
| `Class … Warning: … obsolete/deprecated` | Follow the replacement; check `references/packages-and-idioms.md`. |
| `pdfTeX warning: ... destination with the same identifier has been already used` | Duplicate anchors (repeated `\caption` numbering, `\appendix` resets, `\include` reusing counters). Use `hypertexnames=false` or fix numbering. |

## Bibliography specifics
1. Identify the system: `\usepackage{biblatex}` + `\addbibresource{}` ⇒ **biber**; `\bibliography{}` + `\bibliographystyle{}` ⇒ **bibtex**.
2. Build with `latexmk` (auto-detects). Manual order: LaTeX → biber/bibtex → LaTeX → LaTeX.
3. Read `<root>.blg`: `I couldn't open database file`, `Repeated entry`, `Illegal, another \bibdata command`, `Biber: ERROR - BibTeX subsystem … syntax error` name the exact entry/line.
4. Common `.bib` issues: unbalanced braces, missing comma between fields, `%` unescaped in URLs, non-ASCII with old BibTeX (use biber or `{\'e}`), keys with special characters, duplicate keys, wrong entry type or missing required fields (`journaltitle`/`journal`, `year`/`date`).
5. `biber: Cannot find control file` → run LaTeX first, and make sure the output dir/`-outdir` matches biber's expectations (latexmk passes it).
6. Uncited entries: `\nocite{*}` shows all; otherwise only cited entries appear.
7. Sorting/label issues with accents or non-English languages: biblatex `sortlocale`, `\usepackage[…language=…]`, biber handles Unicode sorting (BibTeX doesn't).

## Glossaries, index, nomenclature
- `makeindex`/`xindy`/`makeglossaries`/`bib2gls` are separate passes; latexmk runs them only when configured (`$makeindex`, custom dependencies in `.latexmkrc`, e.g. `add_cus_dep('glo','gls',0,'run_makeglossaries')`). If entries are missing, that pass didn't run.

## Overfull / Underfull boxes
- `Overfull \hbox (Npt too wide)`: content sticks into the margin. Sources: long unbreakable words/URLs, wide tables, math lines, `\texttt` code, images set wider than `\linewidth`.
  - Text: `microtype` first, rephrase, `\-` hint hyphenation, `\sloppy` locally (in a group) or `\emergencystretch=3em` (preamble) — never global `\sloppy` as a fix-all.
  - URLs: `xurl`, `\url{}`; `\seqsplit{}` (seqsplit) for long identifiers/hashes.
  - Tables: `tabularx`/`p{}` columns, smaller font (`\small`, `\footnotesize`), `\setlength{\tabcolsep}{3pt}`, `landscape` (pdflscape/rotating), or split; `\resizebox` last.
  - Math: `align`/`multline`/`split`, break with `\\` and `&`.
  - Small values (<1–2 pt) are invisible; report the large ones.
- `Underfull \hbox (badness N)`: lines stretched too loose (justified text, narrow columns, `\\` in paragraphs). Fix with rewording, `\raggedright`/ragged2e (`\RaggedRight`) for narrow columns, or `hyphenat`/`babel` hyphenation for the language.

## Encoding and fonts
- File must be UTF-8. Detect wrong encoding: `file main.tex` (Unix) or open in an editor that shows it. Windows editors sometimes save UTF-8 with BOM or ANSI; BOM is tolerated by modern kernels, ANSI is not.
- pdfLaTeX: `\usepackage[T1]{fontenc}`; `\usepackage[utf8]{inputenc}` is redundant on current kernels (harmless).
- XeLaTeX/LuaLaTeX: `fontspec`; do not load `inputenc`/`fontenc`/`lmodern` for text; math via `unicode-math` (`\setmathfont{Latin Modern Math}`).
- Symbols: `textcomp` is built in; `\textmu`, `\texteuro`, `\textdegree` work in text mode; in math use `\mu`, `\degree` (`siunitx`/`gensymb`).
- Non-Latin scripts: `babel` with the right language + a font that covers it (LuaLaTeX/XeLaTeX); RTL via `babel`/`bidi`.

## Triage order when nothing is obvious
1. Is it the right root file, engine and bib tool? (Orient.)
2. Delete generated files (`latexmk -C`) and rebuild once.
3. Read the first `!`.
4. Bisect the document.
5. Compile a minimal example with the same class/packages.
6. Look for version skew: outdated distribution vs new package; `tlmgr update --all` (TeX Live) / MiKTeX Console update. A package that "worked yesterday" often broke because of an update — check the package's changelog/`\listfiles` versions.
7. Only then suspect exotic causes (shell-escape, OneDrive/antivirus file locks on Windows, paths with special characters).
