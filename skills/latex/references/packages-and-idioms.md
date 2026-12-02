# Packages, idioms and recipes

Contents: obsolete → modern · package load order · document classes · math · tables · figures · bibliography · cross-refs · code · tikz/pgfplots · i18n · minimal templates · accessibility/tagging

## Obsolete → modern (l2tabu and current practice)

| Avoid | Use |
|---|---|
| `\bf \it \rm \sc \tt \sl` (font switches, break in some contexts) | `\textbf{} \textit{} \textrm{} \textsc{} \texttt{} \textsl{}` or `\bfseries \itshape …` |
| `$$ … $$` | `\[ … \]` or `equation`/`align` |
| `eqnarray` | `align` / `aligned` / `gather` (amsmath) |
| `\over \atop \choose` | `\frac`, `\binom`, `\genfrac` |
| `\def`, `\newif` for user macros | `\newcommand`, `\NewDocumentCommand` |
| `\centerline`, `\center` inside floats | `\centering` |
| `\usepackage{a4}`, `a4wide`, `fullpage`, manual `\textwidth` | `\documentclass[a4paper]{…}` + `geometry` |
| `epsfig`, `psfig`, `epsf` | `graphicx` (`\includegraphics`) |
| `subfigure`, `subfig` | `subcaption` (or `subfigure` env from it) |
| `caption2` | `caption` |
| `times`, `palatino`, `helvet` (packages) | `mathptmx`/`newtx`, `newpx`, `tgtermes`/`tgpagella`, `libertinus`, or `fontspec` |
| `umlaute`, `isolatin`, `latin1`-style | UTF-8 (default input) |
| `oldgerman`, `german` package | `babel` with `ngerman` |
| `scrpage2` | `scrlayer-scrpage` (KOMA) or `fancyhdr` |
| `xy` for new diagrams | `tikz` (`tikz-cd` for commutative diagrams) |
| `natbib` in new projects | `biblatex` + Biber (unless the journal template needs natbib/BibTeX) |
| `citation` via manual `thebibliography` | `.bib` database |
| `\usepackage{ae}`, `aecompact` | `\usepackage[T1]{fontenc}` + `lmodern` |
| `\newcommand` with `\@` internals in documents | keep internals in `.sty`/`\makeatletter` blocks |
| `nag` warning package | Still useful: `\RequirePackage[l2tabu,orthodox]{nag}` first line, reports obsolete usage |
| `dvips`/`dvipdfm` workflow | direct PDF via `pdflatex`/`lualatex`/`xelatex` |
| `\vspace{-…}` hacks, manual `\\\\` | fix the structure (float parameters, `titlesec`, `enumitem`) |
| `fancyvrb`-less verbatim in arguments | `\verb` only outside arguments; use `\lstinline`/`\mintinline` in arguments |
| `bibtex` + `.bst` for multilingual work | `biblatex` + `biber` |
| `hyperref` options `pdftex`/`dvips` driver hacks | none: driver auto-detected |
| Latin Modern via `cm-super` | `lmodern` + `T1` |

## Package load order (rules of thumb)
1. `\RequirePackage{nag}` (optional) → `\documentclass`.
2. Encoding/font: `fontspec`/`unicode-math` (Lua/Xe) **or** `[T1]{fontenc}` + font package (pdfLaTeX).
3. Language: `babel` (or `polyglossia`), then `csquotes`.
4. Math: `amsmath`, `amssymb`, `mathtools`, then `unicode-math`/`newtx` (font packages after amsmath per their docs).
5. Layout/typography: `geometry`, `microtype`, `setspace`, `titlesec`, `enumitem`, `booktabs`, `caption`.
6. Graphics/tables: `graphicx`, `xcolor`, `tikz`, `pgfplots`, `tabularx`/`longtable`, `siunitx`.
7. `biblatex` (after language packages) with `\addbibresource`.
8. `hyperref` (near-last), then `cleveref`/`autonum`/`bookmark`, then `glossaries` (after hyperref) and packages that must follow it (`xurl` may go before).
Load conflict? Check the package manual's "compatibility" section; `texdoc <pkg>` opens it. Prefer ≤ ~15 direct packages.

## Document classes
- **article/report/book**: LaTeX standard. `\documentclass[11pt,a4paper]{article}`.
- **KOMA-Script** (`scrartcl`, `scrreprt`, `scrbook`, `scrlttr2`): better typography/defaults, `typearea`, and a rich class-option set (`headings=small`, `parskip=half`, `fontsize=11pt`).
- **memoir**: monolithic book/thesis class (don't combine with titlesec/fancyhdr/geometry without reading its manual).
- **beamer**: slides; themes via `\usetheme{metropolis|Madrid|…}`. Fragile content (verbatim, minted) needs `\begin{frame}[fragile]`.
- **standalone**: single figure/table/TikZ compiled cropped; can be `\input` back into a main doc.
- Institutional/journal classes (IEEEtran, acmart, elsarticle, llncs, revtex, abntex2, etc.): follow their sample file and manual; don't fight class-defined fonts, margins, or bib styles. `abntex2` (Brazilian ABNT): uses `abntex2cite` or `abntex2-alf`/`biblatex-abnt`; keep the class's bib style.

## Math
```latex
\usepackage{amsmath,mathtools,amssymb}
\begin{equation}\label{eq:energy}
  E = mc^2
\end{equation}
\begin{align}
  a &= b + c \label{eq:a}\\
  d &= e
\end{align}
```
- Numbering: `equation`, `align` (numbered); `align*`, `\[ \]` (unnumbered). Subequations: `\begin{subequations}`.
- `\text{…}` for words; `\operatorname{argmax}` or `\DeclareMathOperator{\argmax}{arg\,max}`.
- Vectors/matrices: `pmatrix`, `bmatrix`; `\mathbf{x}` (`\boldsymbol`/`\bm`, `\symbf` with unicode-math) for bold.
- Delimiters: `\left( … \right)` only when heights vary; otherwise `\bigl(` `\bigr)`. `\lVert x \rVert`, `\lvert x \rvert` (mathtools: `\DeclarePairedDelimiter\abs{\lvert}{\rvert}`).
- Units/numbers: `siunitx` (`\qty{9.81}{\meter\per\second\squared}`, `\num{1.23e-4}`, older `\SI{…}{…}`).
- Theorems: `amsthm` + `\newtheorem{theorem}{Theorem}[section]`; `thmtools` for lists/customisation.
- Algorithms: `algorithm2e` or `algpseudocode` (`algorithmicx`); float via `algorithm`.
- Chemistry: `mhchem` (`\ce{H2O}`); physics helpers: `physics2`.

## Tables
```latex
\usepackage{booktabs,tabularx,siunitx,array}
\begin{table}[tbp]
  \centering
  \caption{Descriptive caption above tables.}\label{tab:results}
  \begin{tabularx}{\linewidth}{@{}l S[table-format=3.2] X@{}}
    \toprule
    Model & {Score} & Notes \\
    \midrule
    A     & 12.34   & baseline \\
    B     & 101.50  & tuned \\
    \bottomrule
  \end{tabularx}
\end{table}
```
- Caption above for tables, below for figures (typical convention; follow the project).
- No vertical rules; group with `\cmidrule(lr){2-3}`; `\multicolumn{n}{c}{…}`; multi-row via `multirow`.
- Wrapped cells: `p{3cm}`, `X` (tabularx), `\makecell`, or `tabularray`. Non-column text inside `S` columns must be braced: `{Score}`.
- Long/multipage: `longtable` (repeat header with `\endhead`) or `xltabular`; wide: `landscape`/`sidewaystable`.
- Generated tables: write them with code (pandas `df.to_latex(index=False, escape=True)`, R `xtable/kable`) into `tables/x.tex` and `\input{tables/x}`; regenerate rather than edit.
- Escape `%`, `_`, `&`, `#` in cell data (`escape=True` does it).
- Color rows: `xcolor[table]` + `\rowcolors{2}{gray!10}{white}`.

## Figures
```latex
\usepackage{graphicx}\graphicspath{{figures/}}
\begin{figure}[tbp]
  \centering
  \includegraphics[width=0.8\linewidth]{plot}   % no extension: engine picks pdf/png/jpg
  \caption{What the reader should see.}\label{fig:plot}
\end{figure}
```
- Vector where possible (export plots as PDF). Rasters ≥ 300 dpi at final size. SVG: convert to PDF (`inkscape --export-type=pdf`) or use `svg` package with `-shell-escape`.
- Side by side: `subcaption` (`\begin{subfigure}{0.48\linewidth}`), or `\includegraphics` in a `minipage`.
- Placement stubborn? Fix content size, use `[!tbp]`, `placeins` `\FloatBarrier`, adjust `\floatpagefraction`; `[H]` (float package) forces "here" and can leave large gaps.
- Accessibility/alt text: `\includegraphics[alt={…}]` with recent kernels + tagging (below).

## Bibliography

### biblatex + Biber (recommended for new work)
```latex
\usepackage[style=authoryear,backend=biber]{biblatex}   % or numeric, alphabetic, apa, ieee, abnt (biblatex-abnt)
\addbibresource{references.bib}
...
\parencite{key}  \textcite{key}  \cite{key}  \autocite{key}
...
\printbibliography            % at the place the list should appear
```
Key options: `sorting=nyt|none|ynt`, `maxbibnames`, `giveninits`, `doi=true`, `url=false`, `language=…` (via babel). Bib styles per field: `apa` (`biblatex-apa`), `ieee` (`biblatex-ieee`), `chem-acs`, etc.

### natbib + BibTeX (legacy/journal requirement)
```latex
\usepackage[numbers,sort&compress]{natbib}   % or authoryear
\bibliographystyle{plainnat}                 % class/journal may dictate .bst
\citep{key} \citet{key}
\bibliography{references}
```

### `.bib` entry hygiene
```bibtex
@article{knuth1984,
  author  = {Knuth, Donald E.},
  title   = {Literate Programming},
  journal = {The Computer Journal},
  year    = {1984},
  volume  = {27},
  number  = {2},
  pages   = {97--111},
  doi     = {10.1093/comjnl/27.2.97},
}
```
- Protect capitals `{DNA}`, `{COVID-19}`; use `--` for page ranges; `and` separates authors; corporate authors in double braces `{{World Health Organization}}`.
- Never fabricate entries or DOIs; if metadata can't be verified, mark it (`note = {TODO verify}`) and tell the user.
- Web sources: `@online` (biblatex) / `@misc` with `url` and `urldate`.
- Prefer one canonical key style (e.g., `authorYEARkeyword`).

## Cross-references
- `\label{sec:intro}` after `\section`; `\ref`, `\pageref`, `\eqref{eq:x}` (amsmath, adds parentheses).
- `hyperref` links all; `cleveref` (`\cref{fig:a,fig:b}` → "figures 1 and 2"; load after hyperref; set language via babel).
- Appendix: `\appendix` before the appendix sections; separate numbering via `appendix` package if needed.
- TOC/LoF/LoT: `\tableofcontents`, `\listoffigures`, `\listoftables` — need two passes.

## Code
- `listings`: `\usepackage{listings}\lstset{basicstyle=\ttfamily\small,breaklines=true,columns=fullflexible}`; `\lstinputlisting[language=Python]{src/x.py}`. UTF-8 in listings needs `literate` mappings or Lua/XeLaTeX.
- `minted`: `\begin{minted}{python}…\end{minted}`; requires Python + Pygments + `-shell-escape`; cache with `cache` option. Note `minted` v3 uses `latexminted` (TeX Live 2024+).
- Inline code: `\texttt{}` with escapes, `\lstinline|…|`, `\mintinline{py}{…}`.

## TikZ / PGFPlots
- `\usepackage{tikz}\usetikzlibrary{arrows.meta,positioning,calc,shapes.geometric,fit}`; `\usepackage{pgfplots}\pgfplotsset{compat=newest}`.
- Data plots from CSV: `\addplot table[x=a,y=b,col sep=comma]{data.csv};`.
- Speed up big documents: compile figures as `standalone` PDFs and include them, or use `\tikzexternalize` (needs `-shell-escape`).
- Diagrams that should be code-reviewable: keep in separate `figures/*.tex` and `\input`.
- Alternatives: export from matplotlib (`savefig('x.pdf')`, or `pgf` backend for consistent fonts), Mermaid → SVG → PDF.

## Language and locale
```latex
% pdfLaTeX / LuaLaTeX
\usepackage[T1]{fontenc}                % pdfLaTeX only
\usepackage[brazilian]{babel}           % or english, ngerman, french, spanish, portuguese...
\usepackage{csquotes}
\enquote{quoted text}
```
- Multiple languages: `\usepackage[main=brazilian,english]{babel}` and `\foreignlanguage{english}{text}` / `\begin{otherlanguage}`.
- Change captions: `\addto\captionsbrazilian{\renewcommand{\figurename}{Figura}}`. Hyphenation is per-language: ensure the document language is set.
- Locale-specific numbers/dates: `siunitx` (`locale`), `datetime2`.

## Minimal templates

**Article (Unicode, LuaLaTeX/XeLaTeX)**
```latex
% !TEX program = lualatex
\documentclass[11pt,a4paper]{article}
\usepackage{fontspec}
\usepackage[english]{babel}
\usepackage{csquotes}
\usepackage{geometry}
\usepackage{microtype}
\usepackage{amsmath}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage[style=authoryear]{biblatex}
\addbibresource{references.bib}
\usepackage{hyperref}
\title{Title}\author{Author}\date{\today}
\begin{document}
\maketitle
\section{Introduction}\label{sec:intro}
Text~\parencite{key}.
\printbibliography
\end{document}
```

**Article (pdfLaTeX)**: same, replacing `fontspec` with
`\usepackage[T1]{fontenc}\usepackage{lmodern}`.

**Beamer**
```latex
\documentclass{beamer}\usetheme{Madrid}
\title{Title}\author{Author}
\begin{document}
\frame{\titlepage}
\begin{frame}{Slide title}
  \begin{itemize}\item Point\end{itemize}
\end{frame}
\end{document}
```

**Standalone figure**
```latex
\documentclass[border=2pt]{standalone}
\usepackage{tikz}
\begin{document}\begin{tikzpicture}\draw (0,0)--(1,1);\end{tikzpicture}\end{document}
```

## Accessibility and tagged PDF (new kernels)
Recent LaTeX kernels (2024–2025) include the tagging project. Opt in only when a requirement exists (PDF/UA, accessible publications) and the class/packages are supported:
```latex
\DocumentMetadata{lang=en, pdfstandard=ua-2, pdfversion=2.0, testphase={phase-III,math,table,title}}
\documentclass{article}   % \DocumentMetadata comes before \documentclass
```
Requires LuaLaTeX (best support) and up-to-date packages; supply `alt=` text for images and use real structure (`\section`, lists, `\caption`). Check `latex-lab` docs (`texdoc latex-lab`) for current status; expect rough edges with older packages.

## Handy `texdoc`-driven discovery
`texdoc <package>` opens the manual; `kpsewhich <file>.sty` finds an installed file; `tlmgr info <pkg>` (TeX Live) or MiKTeX Console shows versions. Prefer the manual over blog posts when behaviour is unclear.
