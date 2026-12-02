# Armadilhas frequentes em ABNT + LaTeX

## Sumário
1. Compilação e ciclo
2. URLs longas
3. Siglas, símbolos, glossário e índice
4. Idiomas
5. Conflitos de pacotes
6. Instalação e versões
7. Verificação visual

## 1. Compilação e ciclo

- Referências vazias, `[?]`, `??`: ciclo incompleto. Use `latexmk -pdf` (BibTeX) ou latexmk com Biber. Sequência manual clássica do abnTeX2: `pdflatex` → `bibtex` → `makeindex` (`.idx`) → `makeindex` (`.nlo`, `-s nomencl.ist -o arquivo.nls`) → `pdflatex` ×2.
- Erro de codificação: todos os arquivos do abnTeX2 são UTF-8; configure o editor (Texmaker/TeXstudio/VS Code) para UTF-8 e evite arquivos salvos como ANSI no Windows (comum ao copiar do Word).
- Sumário/listas defasados: falta rodar duas vezes; `latexmk` resolve.

## 2. URLs longas

Pontual: `\begin{sloppypar}\url{...}\end{sloppypar}`. Global (preâmbulo):
```latex
\usepackage[hyphens]{url}                  % quebra em hífen (pdfLaTeX/XeLaTeX)
\usepackage{microtype}
\tolerance 1414  \hbadness 1414  \emergencystretch 1.5em
\widowpenalty=10000  \raggedbottom
\hypersetup{breaklinks=true}
```
Na bibliografia (abntex2cite): `\usepackage[alf, abnt-url-package=url]{abntex2cite}`; em DVI/latex use `breakurl` com `hyphenbreaks`. No biblatex: `\usepackage{xurl}` e `\setcounter{biburlnumpenalty}{100}` (e `biburlucpenalty`, `biburllcpenalty`).

## 3. Siglas, símbolos, glossário e índice

- Lista de siglas/símbolos simples: ambientes `siglas` e `simbolos` (ordem manual).
- Glossário com ordenação correta em português: `\usepackage[xindy={language=portuguese}, nonumberlist=true]{glossaries}` + `makeglossaries "arquivo"`; exige **xindy** (incomum em Windows/MiKTeX). Sem xindy, a ordenação por makeindex erra acentos: ordene à mão ou use `glossaries` com `sort=def`.
- Índice remissivo: `\makeindex` no preâmbulo, `\index{}` no texto, `\printindex` no fim; `latexmk` precisa rodar `makeindex` (`$makeindex` no `.latexmkrc`, ou build manual).
- Lista de quadros: `\listofquadros` (ambiente `quadro`); tabelas do IBGE, sem fechar as laterais.

## 4. Idiomas

- Resumo em inglês: inclua `english` nas opções da classe (antes de `brazil`) e use `\begin{resumo}[Abstract]` com `\selectlanguage{english}` dentro do ambiente; o modelo traz o padrão.
- Trecho em outro idioma: `\foreignlanguage{english}{...}`; termo estrangeiro em itálico segundo o manual.
- Aspas: use `csquotes` (`\enquote{}`) se o modelo carregar; senão aspas `` ``...'' `` ou `«»` conforme a instituição.

## 5. Conflitos de pacotes

| Evitar sobre abntex2 | Motivo |
|---|---|
| `geometry`, `fancyhdr`, `setspace`, `titlesec`, `tocloft`, `caption`/`subcaption` sem cuidado | a classe é memoir, que já tem esses recursos; use `\setlrmarginsandblock`, `\pagestyle`, `\OnehalfSpacing`, `\chapterstyle`, `\subcaption` do memoir |
| `natbib`, `cite` | conflitam com abntex2cite |
| `abntex2cite` + `biblatex` | incompatíveis |
| `babel` extra | já carregado via opções da classe |

Se o usuário precisar de `subcaption`/`tocloft` por obrigação do modelo, adicione no fim do preâmbulo e teste o sumário e as listas.

## 6. Instalação e versões

- MiKTeX defasa em relação ao CTAN; atualize pelo console (`miktex packages update`) ou o instalador. TeX Live: `tlmgr update --all`.
- Windows sem TeX instalado: instalar MiKTeX ou TeX Live, ou usar Overleaf (tem modelos abnTeX2 prontos). Veja `latex/references/toolchain.md`.
- abnTeX2 e abnTeX 1 convivem; documentos escolhem pela classe/pacote.
- Versão do abnTeX2 no log: `\listfiles` no fim do documento.

## 7. Verificação visual

O log não mostra desconformidades de layout. Converta páginas para imagem e olhe capa, folha de rosto, sumário, uma página com citação longa, uma com figura+fonte, e a primeira de Referências (comando de conversão na skill `latex`, seção "Converting, generating, previewing").
