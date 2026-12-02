---
name: abnt-latex
description: Como escrever, formatar, compilar e revisar trabalhos acadêmicos brasileiros (TCC, monografia, dissertação, tese, projeto de pesquisa, artigo, relatório) em LaTeX segundo as normas da ABNT — classe abnTeX2, abntex2cite (BibTeX), biblatex-abnt (Biber), citações (NBR 10520), referências (NBR 6023), estrutura (NBR 14724), sumário, resumo, ficha catalográfica, listas, apêndices e anexos. Complementa a skill `latex` (que cuida de build, erros e ferramentas). Use sempre que o usuário mencionar ABNT, abntex2, TCC/monografia/dissertação/tese em LaTeX, normas brasileiras, "formatar nas normas", referências ou citações no padrão ABNT, "Referências" saindo como "Bibliografia", sobrenome em maiúsculas nas citações, ou pedir template de trabalho acadêmico brasileiro, ou incluir trechos de código/listagens/caixas de código (padrão VS Code escuro) — mesmo que ele diga só "formata meu TCC" ou "arruma as referências".
---

# ABNT em LaTeX

Esta skill **complementa** a skill `latex`: aqui ficam as regras e decisões específicas da ABNT; motor, `latexmk`, leitura de log, erros genéricos e ferramentas ficam lá. Carregue as duas. Em conflito, vale a regra mais específica daqui.

## Por que isto exige cuidado

As normas ABNT mudaram e o ecossistema LaTeX não acompanhou de forma uniforme. Estado verificado em pesquisa (set/2026; reconfirme se o usuário depender disso):

| Norma | Edição vigente | O que o abnTeX2 implementa |
|---|---|---|
| NBR 14724 (trabalhos acadêmicos) | **2024** (dez/2024) | 2011 |
| NBR 10520 (citações) | **2023** | 2002 |
| NBR 6023 (referências) | **2025** (mai/2025) | 2002 |
| NBR 6022, 6024, 6027, 6028, 15287 | ver `references/normas.md` | conforme README do abnTeX2 |

abnTeX2 está em **1.9.7 (2018)** e biblatex-abnt em 3.4, ambos baseados nas edições antigas. Consequência prática: um documento "perfeito no abnTeX2" ainda segue o layout de 2011 e cita/referencia no estilo de 2002. Muitas instituições ainda exigem o modelo antigo, outras já adotaram o novo. **Não escolha por conta própria: descubra qual vale (passo 1).**

## 1. Orientar antes de editar

1. **Modelo institucional?** Procure classe/`.sty`/pasta de template da universidade (UTFPR, UFES, USP, UFRGS etc. publicam os seus) e manual do curso. O modelo institucional e o manual da biblioteca **prevalecem** sobre a ABNT genérica e sobre esta skill; não "corrija" o que ele define.
2. **Sem modelo**: pergunte (uma vez, objetivo) qual edição a instituição exige: (a) clássica 2011/2002 via abnTeX2, ou (b) atualizada 2024/2023/2025. Se o usuário não sabe, use (a) para compatibilidade e avise das diferenças da tabela acima.
3. **Detectar o que já existe**: `\documentclass{abntex2}`? `abntex2cite` ⇒ BibTeX; `biblatex` com `style=abnt` ⇒ Biber; `article`+`geometry` ⇒ ABNT feita à mão (veja `references/manual-sem-classe.md`).
4. Motor: abnTeX2 funciona em pdfLaTeX (padrão dos modelos: `lmodern`+`T1`+`utf8`) e também em LuaLaTeX/XeLaTeX com `fontspec`. Mantenha o que o projeto usa.
5. Confira se há TeX instalado (`latexmk --version`). Nesta máquina Windows não havia; não afirme que compila sem ter rodado.

## 2. Escolha do caminho técnico

| Caminho | Quando | Compilar |
|---|---|---|
| **A. abntex2 + abntex2cite** | Padrão, modelos canônicos, instituições no modelo clássico | `latexmk -pdf` (BibTeX) |
| **B. abntex2 + biblatex-abnt** | Precisa de `\textcite`, ibid/op. cit. em nota, ajustes finos de nomes | `latexmk -pdf` com Biber |
| **C. Modelo da instituição** | Existe | como o modelo diz |
| **D. `abnt2025-latex` (comunitário)** | Usuário quer a 14724:2024/10520:2023 já implementadas | manual; **não está no CTAN**, 16 commits, MIT: trate como imaturo, teste antes e avise |

Não misture A e B: `abntex2cite` e `biblatex` no mesmo documento conflitam. Trocar de A para B exige mudar preâmbulo, comandos de citação e `.bib`.

## 3. Esqueleto (caminho A; modelo canônico do abnTeX2)

```latex
\documentclass[12pt, openright, twoside, a4paper, brazil]{abntex2}
% idioma principal por último; adicione english etc. antes de brazil se houver resumo em inglês
\usepackage{lmodern}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{indentfirst, graphicx, microtype}
\usepackage[alf]{abntex2cite}      % ou [num]

\titulo{Título do trabalho}
\autor{Nome Completo}              % vários: \autor{A \and B}
\orientador{Prof. Dr. Nome}
\instituicao{Universidade ...}
\tipotrabalho{Trabalho de Conclusão de Curso}
\preambulo{Trabalho apresentado ao curso de ... como requisito para ...}
\local{Cidade}
\data{2026}

\begin{document}
\frenchspacing
\imprimircapa
\imprimirfolhaderosto*
% pré-textuais: ficha catalográfica, errata, folha de aprovação, dedicatória,
% agradecimentos, epígrafe, resumo (+ abstract), listas, sumário
\textual
% seções: \chapter{...} \section{...}
\postextual
\bibliography{referencias}         % Referências (obrigatório)
% \begin{apendicesenv} ... \begin{anexosenv} ... \printindex
\end{document}
```

Ordem e comandos completos, ambientes (`resumo`, `siglas`, `simbolos`, `citacao`, `quadro`) e opções: `references/estrutura-abntex2.md`. Comece sempre do **modelo canônico** (`abntex2-modelo-trabalho-academico.tex`, instalado com o abnTeX2 ou em github.com/abntex/abntex2) em vez de escrever do zero: ele já encadeia tudo na ordem correta.

## 4. Regras que mais geram erro

- **Não redefina** margens, espaçamento, fontes de título ou numeração se a classe já cuida disso. Margens da NBR 14724: 3 cm esquerda/superior, 2 cm direita/inferior; texto 12 pt, entrelinha 1,5; simples em citação longa, notas, referências, legendas.
- **Citação direta longa** (>3 linhas): ambiente `citacao` (recuo 4 cm, fonte menor, sem aspas). Até 3 linhas: entre aspas no parágrafo, use `\enquote` só se `csquotes` estiver carregado.
- **Figuras/tabelas/quadros**: título **acima**, `\fonte{...}` **abaixo** (obrigatória; obra própria: "Elaborado pelo autor" ou "Elaboração própria"), `\legend`/`\nota` conforme necessário. Quadro (`quadro`) ≠ tabela (`table`, sem bordas laterais, IBGE).
- **Numeração de páginas**: pré-textuais contadas e **não numeradas**; número aparece a partir da primeira página textual (a classe faz isso; não force `\pagenumbering` sem necessidade).
- **Seções**: numeração progressiva até 5 níveis; primárias em maiúsculas/negrito (a classe faz). Na 14724:2024 o texto usa "seções", não "capítulos"; o comando `\chapter` continua sendo o primeiro nível, mas evite a palavra "capítulo" no texto.
- **Referências**: título "REFERÊNCIAS" centralizado, sem numeração, alinhadas à esquerda, espaço simples, uma linha em branco entre itens; com abntex2cite/biblatex-abnt é gerado pelo estilo, não escreva à mão.
- **Sigla/título em maiúsculas no `.bib`**: proteja com chaves `{SAEB}`; nomes compostos `Barbosa{ }Neto`; acentos no início do campo `{\'I}talo`. Detalhes em `references/citacoes-referencias.md`.
- **Código-fonte**: sempre em **caixa escura estilo VS Code Dark+** (fundo `#1E1E1E`, texto `#D4D4D4`, palavras-chave azul `#569CD6`, controle magenta `#C586C0`, strings laranja `#CE9178`, comentários verde `#6A9955`, números `#B5CEA8`, funções `#DCDCAA`, tipos `#4EC9B0`), fonte monoespaçada (Consolas/Cascadia com Lua/XeLaTeX; `inconsolata` em pdfLaTeX), `\small`, espaço simples, `listings` + `tcolorbox[most]` (breakable, sem `minted`/`-shell-escape`). Título do código **acima** da caixa e `Fonte:` **abaixo**, como nas demais ilustrações; nada de `frame=` do listings dentro da caixa. Preâmbulo pronto, acentos em pdfLaTeX, Python/SQL, legenda ABNT e variante clara (impressão P&B) em `references/codigo-vscode.md`. Se o modelo da instituição definir outro estilo de código, o modelo prevalece.
- **Citar**: sempre com página em citação direta (`\cite[p.~23]{chave}`); `\citeonline{}` para autor integrado ao texto (abntex2cite) ou `\textcite{}` (biblatex-abnt); `\apud{original}{citado}` para citação de citação (nos dois).

## 5. Build

- Caminho A: `latexmk -pdf -interaction=nonstopmode -file-line-error "main.tex"` já roda BibTeX. Índice remissivo e glossário/siglas precisam de `makeindex`/`makeglossaries`; latexmk cobre com configuração (veja `references/armadilhas.md`).
- Caminho B: Biber é obrigatório; "citações [?]" em biblatex-abnt quase sempre é BibTeX no lugar de Biber, ou versão antiga de biblatex/biber.
- Depois do build, verifique: `Referências` (não "Bibliografia"), sem `[?]`/`??`, sumário completo, listas geradas, capa e folha de rosto sem overfull, páginas pré-textuais sem número.
- Erros genéricos de LaTeX: skill `latex` (`references/errors.md`).

## 6. Checklist de conformidade (revisão)

Ao revisar um trabalho já pronto, cheque nesta ordem e reporte o que **não pôde verificar** (por exemplo, exigências do manual da instituição):
1. Elementos obrigatórios: capa, folha de rosto, folha de aprovação (trabalhos de graduação/pós), resumo + abstract com palavras-chave, sumário, referências.
2. Layout (margens/fonte/entrelinha) vindo da classe, sem sobrescritas suspeitas (`grep` por `\geometry`, `\setlength{\parindent`, `\linespread`, `\usepackage{geometry}`).
3. Citações: formato de autor consistente com a edição escolhida (maiúsculas 2002 vs. só iniciais 2023), página nas diretas, `apud` correto.
4. Referências: cada `\cite` existe no `.bib`; nenhum item sem uso; campos mínimos (autor, título, local, editora, ano; URL + data de acesso para online).
5. Ilustrações/tabelas/códigos: título acima, fonte abaixo, todas citadas no texto; caixas de código no padrão VS Code Dark+ (`references/codigo-vscode.md`), sem faixa branca, acentos corretos.
6. Estilo do texto: "seção" em vez de "capítulo" se seguir a 14724:2024.

## Arquivos de referência (leia sob demanda)

- `references/normas.md`: o que mudou em 14724:2024, 10520:2023, 6023:2025 e o impacto em cada caminho técnico; fontes.
- `references/estrutura-abntex2.md`: ordem dos elementos, comandos e ambientes do abnTeX2, opções da classe, layout.
- `references/citacoes-referencias.md`: abntex2cite vs biblatex-abnt (opções, comandos, campos `.bib`), correções de maiúsculas, URLs, "Referências", apud.
- `references/codigo-vscode.md`: caixas de código estilo VS Code escuro (paleta Dark+, `listings`+`tcolorbox`, Python/SQL, legenda/fonte ABNT, variante clara, armadilhas). Leia sempre que o documento tiver código.
- `references/armadilhas.md`: problemas frequentes e correções (bibliografia vazia, URLs longas, glossário/siglas, idiomas, MiKTeX defasado).
- `references/manual-sem-classe.md`: ABNT sem abnTeX2 (`article`/`report` + geometry + setspace), quando o modelo obriga outra classe.
