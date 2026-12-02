# Toolchain: distributions, engines, latexmk, editors, CI

Contents: engine matrix · distributions · latexmk recipes · Windows/PowerShell notes · shell-escape safety · CI · linting/formatting · editor setup · Overleaf/collab · fallbacks when nothing is installed

## Engine matrix

| Engine | Use when | Fonts/Unicode | Notes |
|---|---|---|---|
| **LuaLaTeX** | Default for new docs; Lua scripting; tagged PDF; heavy TikZ/pgfplots (dynamic memory) | UTF-8 native, OpenType via `fontspec`, `unicode-math` | Slower start-up, font cache on first run. LaTeX team recommends it as the primary modern engine. |
| **XeLaTeX** | Need system fonts/complex scripts, existing XeTeX projects, Tectonic | UTF-8, OpenType via `fontspec` | No microtype protrusion features as complete as pdfTeX/LuaTeX; fine otherwise. |
| **pdfLaTeX** | Journal/publisher templates that mandate it, arXiv-style submissions, fastest builds, legacy docs | Needs `fontenc`; limited Unicode | Best microtype support; widest package compatibility. |
| latex + dvips/dvipdfmx | Only for PSTricks/legacy or Japanese (upLaTeX/pLaTeX with dvipdfmx) | | Avoid otherwise. |

Rule: **respect the project's existing engine**; switching engines changes fonts, spacing and pagination. `fontspec`/`unicode-math` ⇒ Lua/Xe only. `\usepackage{pstricks}`, `\pdfoutput`, `pdftex.def` tricks ⇒ pdfLaTeX/DVI paths.

Engine selection in-source: `% !TEX program = lualatex` (first lines; honoured by TeXworks, TeXstudio, LaTeX Workshop with setting, Overleaf via compiler menu/`latexmkrc`). Reliable project-wide: `.latexmkrc` (next section).

## Distributions

| | TeX Live | MiKTeX | Tectonic |
|---|---|---|---|
| Platforms | Win/Linux/macOS | Win/Linux/macOS | Win/Linux/macOS |
| Size | 4–8 GB full; `scheme-basic`/`small` + `tlmgr install` | small base, installs packages on demand | ~ tens of MB, downloads bundle on demand |
| Engines | pdfTeX, XeTeX, LuaTeX, all tools (latexmk, biber, chktex, latexindent) | same (latexmk needs Perl installed) | single XeTeX-based engine (`tectonic main.tex`), auto reruns, no Biber (use BibTeX, or biblatex via `biber` external unsupported) |
| Best for | Reproducibility, CI, full features | Windows users wanting auto-install | Quick/simple builds, embedded use |
| Update | `tlmgr update --all` (yearly releases; frozen version after release, e.g. TeX Live 2026) | MiKTeX Console → Updates | `tectonic -X` bundle updates |

Install pointers (verify current versions/URLs before pasting):
- **Windows**: `winget install MiKTeX.MiKTeX` (auto-install packages, needs Perl for latexmk: Strawberry Perl) or TeX Live installer (`install-tl-windows.exe`) / `choco install texlive`. Biber ships with both. Restart the shell so `PATH` updates.
- **macOS**: `brew install --cask mactex-no-gui` (or `basictex` + `sudo tlmgr install latexmk biber …`).
- **Linux**: `apt install texlive-full` (or `texlive-latex-extra texlive-luatex texlive-bibtex-extra biber latexmk` for lighter). Debian's TeX Live can lag; use upstream `install-tl` for the latest.
- **Docker/CI**: `texlive/texlive` or `ghcr.io/xu-cheng/texlive-full`; `latex-action` for GitHub.

Missing packages:
- TeX Live: `tlmgr search --global --file "/pkgname.sty"` → `tlmgr install <collection/package>` (may need admin/`--usermode`).
- MiKTeX: enable "install missing packages: always" (batch runs fail otherwise on the prompt) or `mpm --install=<pkg>`.

## latexmk recipes

Basic:
```
latexmk -lualatex -interaction=nonstopmode -file-line-error -halt-on-error -synctex=1 "main.tex"
latexmk -pdf     ...     # pdfLaTeX          latexmk -xelatex ...    # XeLaTeX
latexmk -pvc "main.tex"   # rebuild on change (interactive session; run in background/watch)
latexmk -c "main.tex"     # remove aux (keeps PDF)     latexmk -C "main.tex"   # remove PDF too
```

`.latexmkrc` at project root (Perl syntax; auto-loaded, project file overrides `~/.latexmkrc`):
```perl
$pdf_mode = 4;                       # 1=pdflatex 4=lualatex 5=xelatex 3=ps2pdf
$lualatex = 'lualatex -interaction=nonstopmode -file-line-error -synctex=1 %O %S';
$biber    = 'biber %O %S';
$bibtex_use = 1.5;                   # run bibtex only when .bib is present (don't delete .bbl on -C, see docs)
$out_dir  = 'build';                 # optional
$clean_ext = 'synctex.gz run.xml bbl bcf nav snm vrb';   # extra files removed by -c
@default_files = ('main.tex');
# glossaries:
add_cus_dep('glo', 'gls', 0, 'run_makeglossaries');
add_cus_dep('acn', 'acr', 0, 'run_makeglossaries');
sub run_makeglossaries {
  my ($base_name, $path) = fileparse($_[0]);
  pushd $path;
  my $return = system "makeglossaries", $base_name;
  popd;
  return $return;
}
```
Flags to remember: `-f` force through errors, `-g` force rebuild, `-shell-escape` (see safety), `-outdir=`/`-auxdir=`, `-e '$pdflatex=q/…/'` for one-off overrides, `-time` timing, `-view=none` (no viewer), `-quiet`.
Errors that mention "latexmk: Maximum runs of latex reached" → find why aux changes each run (unresolved label, oscillating TOC/`\pageref`, `\today` in a checked file); read `.log`.

## Windows / PowerShell notes
- Quote every path (`"C:\Users\me\OneDrive\Área de Trabalho\proj\main.tex"`); spaces and accents in directory names break unquoted commands, and older tools (some biber/makeindex builds) still choke on non-ASCII paths — if a build fails only on this machine, copy the project to a plain ASCII path to test.
- Use forward slashes inside `.tex` (`\includegraphics{figures/plot}`), never backslashes.
- Line endings: LF/CRLF both fine for TeX; keep the repo's existing convention.
- OneDrive/Dropbox folders may lock or partially sync `.aux`/`.pdf` files while building ("Permission denied", "Cannot open file"): pause sync, or build with `-outdir` to a non-synced location (`$env:TEMP`).
- PDF viewers (Acrobat) lock the open PDF; use SumatraPDF or close the file if the output can't be overwritten.
- `perl` missing → latexmk fails on MiKTeX; install Strawberry Perl or use `-pdf` via `miktex`'s `texify`, or `tectonic`.
- PowerShell one-liner: `& latexmk -lualatex -interaction=nonstopmode -file-line-error "main.tex"`; error-only view: `Select-String -Path "main.log" -Pattern '^!|Warning|Overfull|Undefined'`.
- Encoding of `.tex` written by PowerShell: PowerShell 7 writes UTF-8 (no BOM); Windows PowerShell 5 `Out-File` writes UTF-16 by default — that breaks TeX. Use `-Encoding utf8`, or write files with an editor/tool that emits UTF-8.

## Shell-escape safety
`-shell-escape` (needed by `minted`, `svg`, `gnuplottex`, `tikzexternalize`, `pythontex`) lets a `.tex` file run arbitrary commands. Only enable it for documents you trust (your own, or reviewed), never as a reflex to silence an error. Default TeX Live "restricted" mode (`-shell-restricted`) already permits a small whitelist. Prefer alternatives (`listings`, pre-rendered figures) when feasible; when enabling, say so.

## CI (GitHub Actions example)
```yaml
- uses: xu-cheng/latex-action@v3
  with:
    root_file: main.tex
    latexmk_use_lualatex: true
    latexmk_shell_escape: false
- uses: actions/upload-artifact@v4
  with: { name: pdf, path: main.pdf }
```
Fail the job on warnings via a post-step grep for `Undefined`/`Citation.*undefined` in `main.log`. Pin the TeX Live version (Docker tag) for reproducibility; TeX Live is frozen yearly, so an unpinned image can change output.

## Linting and formatting
- **chktex** (`chktex -q -n1 -n8 "main.tex"`): style/logic checker (missing `~` before `\cite`, unescaped spaces after abbreviations). Silence per line with `% chktex 1`, globally in `.chktexrc`. Suggestions, not laws.
- **latexindent** (`latexindent -w -s "main.tex"`; config `latexindent.yaml`): reindent/wrap. Run only when the project already uses it or the user asks — reformatting whole files ruins diffs.
- **lacheck**: older, noisier; skip.
- **nag** package (`\RequirePackage[l2tabu,orthodox]{nag}`) flags obsolete constructs at compile time.
- **biber validation**: `biber --tool --validate-datamodel refs.bib`.
- Spelling: `aspell`/`hunspell -t` (TeX mode) or editor plugin; `ltex` (LanguageTool) LSP for prose grammar.
- Editor LSP: **texlab** (Rust) gives diagnostics/completion/build in VS Code/Neovim/Zed/Helix.

## Editors
- **VS Code + LaTeX Workshop** (James-Yu): builds on save (uses latexmk recipe by default), SyncTeX, in-editor PDF, magic comments `% !TEX program`, `% !TEX root`. Needs a distribution on `PATH`. Settings: `latex-workshop.latex.autoBuild.run`, `latex-workshop.latex.recipes`, `latex-workshop.latex.outDir`.
- **TeXstudio**, **TeXworks** (bundled with MiKTeX/TeX Live), **Overleaf** (cloud; compiler and main file chosen in the menu; extra config via `latexmkrc` at root; default TeX Live version selectable per project; full-project compile logs available).
- Neovim: `vimtex` + `texlab`. Emacs: AUCTeX. JetBrains: TeXiFy.
- Typst is a newer alternative typesetter; do not migrate a LaTeX project unless asked.

## Overleaf / collaborative projects
- Root: main file set in menu (or `% !TEX root`); **never** rename or move the main file blindly. `.latexmkrc` in project root is honoured.
- Uploaded ZIPs/Git-bridge: keep source-of-truth in one place; don't commit build products (`*.aux *.log *.bbl *.bcf *.blg *.out *.toc *.synctex.gz *.fls *.fdb_latexmk`, `build/`), but *do* commit the final PDF only if the project already does.
- Journal submission: often wants a single `.tex` + `.bbl` (no biber run on their side) — generate `.bbl` locally, flatten with `latexpand` (`latexpand --expand-bbl main.bbl main.tex > flat.tex`), and include all figures.

## When nothing is installed or you can't build
1. Say so plainly; don't claim a build succeeded.
2. Offer install commands (see Distributions) but don't install system software without the user's go-ahead.
3. Alternatives that need no local install: Overleaf, `tectonic` binary (single download), Docker `texlive/texlive` image (`docker run --rm -v "${PWD}:/w" -w /w texlive/texlive latexmk -lualatex main.tex`).
4. Edit conservatively and self-review: balanced `{}`, matching `\begin/\end`, escaped specials, every `\ref`/`\cite` key exists (grep labels and `.bib` keys), all `\usepackage` names valid, `\includegraphics` files exist.
   Quick static checks: `grep -o "\\\\label{[^}]*}"` vs `\\ref`; count `\begin{x}` vs `\end{x}`.
