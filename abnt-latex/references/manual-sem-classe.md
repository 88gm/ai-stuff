# ABNT sem abnTeX2

Use quando a instituição impõe outra classe (`article`, `report`, `book`, classe própria) ou o usuário quer partir de LaTeX padrão. Se houver classe institucional, **não sobrescreva** o que ela define; complete só o que falta.

## Preâmbulo mínimo (NBR 14724, autor-data com biblatex)

```latex
\documentclass[12pt,a4paper,oneside]{report}   % twoside se for frente e verso
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage[brazilian]{babel}
\usepackage{lmodern}                            % ou Times/Arial (\usepackage{newtxtext}, helvet)
\usepackage[a4paper,left=3cm,top=3cm,right=2cm,bottom=2cm]{geometry}
\usepackage{setspace}
\onehalfspacing                                 % 1,5 no texto
\usepackage{indentfirst}
\setlength{\parindent}{1.25cm}
\usepackage{csquotes}
\usepackage[style=abnt, backend=biber]{biblatex}
\addbibresource{referencias.bib}
\usepackage{hyperref}                           % por último ou quase
```

Para frente e verso: `twoside` e margens invertidas (`geometry` com `twoside` e `inner=3cm, outer=2cm`, mantendo topo 3 cm/base 2 cm).

## Peças que o abnTeX2 dá de graça e aqui são manuais

| Elemento | Como fazer |
|---|---|
| Numeração de páginas no topo à direita | `\usepackage{fancyhdr}`; `\fancyhead[R]{\thepage}`, `\fancyfoot{}`; pré-textuais sem número (`\pagestyle{empty}` até o início do texto) e contagem contínua (`\pagenumbering{arabic}` na primeira página textual **sem** reiniciar o contador se a contagem começa na folha de rosto: use `\setcounter{page}{N}` calculado) |
| Citação longa (>3 linhas) | ambiente próprio: `\newenvironment{citacao}{\begin{singlespacing}\small\list{}{\leftmargin=4cm\rightmargin=0pt}\item\relax}{\endlist\end{singlespacing}}` |
| Títulos de seção | `titlesec`: primária em caixa alta e negrito, secundária em caixa alta sem negrito etc. (NBR 6024); numeração até 5 níveis |
| Legenda e fonte | `caption` com `labelsep=endash`/`tablename=Tabela`, título acima; a fonte abaixo, em espaço simples e tamanho reduzido: `\par\begingroup\small\textbf{Fonte:} ...\endgroup` |
| Notas e legendas | tamanho 10 pt, espaço simples |
| Sumário | `\tableofcontents`; título "SUMÁRIO" sem numeração, sem constar nele |
| Referências | `\printbibliography[title=REFERÊNCIAS, heading=bibintoc]` ou heading próprio (veja `citacoes-referencias.md`) |
| Folhas especiais (capa, rosto, aprovação) | páginas `titlepage`/`tikz` ou `\newpage` manuais seguindo o manual da instituição |

## Quando não vale a pena

Se o trabalho é TCC/dissertação/tese sem exigência de classe, a manutenção manual custa mais que usar o abnTeX2 e corrigir só o que diverge da edição nova. Ofereça o caminho A/B antes de montar tudo à mão.
