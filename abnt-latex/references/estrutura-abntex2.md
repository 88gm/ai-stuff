# Estrutura e comandos do abnTeX2

Base: modelo canônico `abntex2-modelo-trabalho-academico.tex` (NBR 14724:2011). A classe `abntex2` é uma customização da classe **memoir** (manual do memoir é a referência para tudo que a classe não documenta).

## Sumário
1. Opções da classe
2. Metadados
3. Ordem dos elementos
4. Ambientes e comandos
5. Layout e ajustes permitidos
6. Outros modelos (artigo, projeto, relatório)

## 1. Opções da classe

```latex
\documentclass[12pt, openright, twoside, a4paper, english, french, spanish, brazil]{abntex2}
```
- `twoside` (frente e verso, recomendado pela ABNT), `openright` (seção primária em página ímpar), `a4paper`, `12pt`.
- Idioma: liste os secundários e **`brazil` por último** (idioma principal do documento).
- `article`: formata como artigo (seção como nível máximo, sem quebras pré-textuais); usar para NBR 6022.
- `chapter=TITLE`, `section=TITLE`, `subsection=TITLE`: força maiúsculas nos títulos desse nível.
- Vários idiomas: `\selectlanguage{english}`, `\foreignlanguage{english}{...}`, `\begin{otherlanguage*}{english}`.

## 2. Metadados

```latex
\titulo{...}  \autor{A \and B}  \orientador{...}  \coorientador{...}
\instituicao{...}  \tipotrabalho{Dissertação (Mestrado)}  \preambulo{...}
\local{Cidade}  \data{2026}
```
Modelo canônico também usa `\hypersetup{pdftitle=..., pdfauthor=...}` e `\makeindex`.

## 3. Ordem dos elementos (do modelo canônico)

Pré-textuais (`\pretextual` implícito no início):
1. `\imprimircapa` (obrigatório)
2. `\imprimirfolhaderosto*` (obrigatório; o `*` inclui o verso para a ficha)
3. `\begin{fichacatalografica}` (ficha; em versão eletrônica 14724:2024 logo após a folha de rosto, como página independente)
4. `\begin{errata}` (opcional)
5. `\begin{folhadeaprovacao}` (obrigatória)
6. `\begin{dedicatoria}` · `\begin{agradecimentos}` · `\begin{epigrafe}` (opcionais)
7. `\begin{resumo}` (língua do texto) e `\begin{resumo}[Abstract]` (língua estrangeira), cada um com `\textbf{Palavras-chave}:` (obrigatórios)
8. `\listoffigures*`, `\listofquadros*`, `\listoftables*`, `\begin{siglas}`, `\begin{simbolos}` (com `\pdfbookmark` antes, opcionais)
9. `\tableofcontents*` (obrigatório)

Textuais: `\textual` seguido de `\chapter{Introdução}`, desenvolvimento, conclusão (títulos livres, mas há introdução, desenvolvimento e conclusão).

Pós-textuais: `\postextual`, `\bibliography{arquivo}` (obrigatório), `\begin{apendicesenv}` (`\chapter{...}` vira "APÊNDICE A — ..."), `\begin{anexosenv}`, `\printindex` (opcional).

## 4. Ambientes e comandos úteis

| Uso | Comando/ambiente |
|---|---|
| Citação longa (>3 linhas) | `\begin{citacao} ... \end{citacao}` (opcional `[idioma]`) |
| Alínea / subalínea | `\begin{alineas}\item ...` ; `\alinea{}` / `\subalinea{}` |
| Fonte reduzida (notas, citações) | `\ABNTEXfontereduzida` |
| Quadro | `\begin{quadro}[htb]\caption{}\label{}\begin{tabular}...\fonte{}\end{quadro}` + `\listofquadros` |
| Fonte/nota/legenda | `\fonte{}`, `\nota{}`, `\legend{}` (abaixo da ilustração) |
| Siglas / símbolos | `\begin{siglas}\item[ABNT] Associação ...\end{siglas}` |
| Espaçamento | `\OnehalfSpacing` (padrão), `\SingleSpacing`, `\DoubleSpacing` |
| Título sem numeração | `\chapter*{...}` + `\pdfbookmark[0]{...}{...}` |
| Notas de rodapé com símbolos | `\ABNTEXsymbolfootnote` |

## 5. Layout: o que a classe já resolve e o que pode ajustar

Já implementado (não repetir): margens 3/2 cm (anverso e verso), 12 pt, entrelinha 1,5, títulos por nível, numeração de páginas a partir da primeira textual, cabeçalhos `abntheadings`.

Ajustes documentados e seguros:
```latex
\setlength{\parindent}{1.3cm}
\setlength{\parskip}{0.2cm}
\setlrmarginsandblock{3cm}{2cm}{*}   % só se o modelo institucional mandar diferente
\setulmarginsandblock{3cm}{2cm}{*}
\checkandfixthelayout                % após mexer nas margens
\chapterstyle{abnt}
\pagestyle{abntheadings}
```
Não use `geometry`, `fancyhdr`, `titlesec`, `setspace` em cima do abntex2: a classe é memoir e esses pacotes conflitam ou são redundantes.

## 6. Outros modelos

Os modelos canônicos do abnTeX2 (github.com/abntex/abntex2, pasta `doc/latex/abntex2/examples`) incluem: trabalho acadêmico, artigo científico (NBR 6022), projeto de pesquisa (NBR 15287), relatório técnico (NBR 10719), e exemplos de abntex2cite. Parta do que corresponde ao tipo pedido.
