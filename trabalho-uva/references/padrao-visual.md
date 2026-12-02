# Padrão visual dos trabalhos da UVA

Medido no trabalho de referência `AV1-Compiladores.pdf` (feito no Word), reproduzido por `assets/uva-trabalho.sty`. As imagens das páginas originais estão em `references/exemplo/` (`pagina-1.png` capa, `-2` folha de rosto, `-3` sumário, `-4` texto com quadro, `-7` seções e quadro de código, `-9` figura e código-fonte). Abra-as com a ferramenta de leitura quando for comparar o seu PDF com o original.

## Sumário

1. Página e texto
2. Capa
3. Folha de rosto
4. Sumário
5. Títulos
6. Quadros, código e figuras
7. Onde o modelo Word diverge da ABNT
8. Ajustes finos

## 1. Página e texto

| Item | Valor | Onde vem |
|---|---|---|
| Papel | A4, só frente (`oneside`) | classe |
| Margens | 3 cm superior/esquerda, 2 cm inferior/direita | abntex2 |
| Fonte | Times 12 pt (`newtxtext`); código em Inconsolata (`zi4`) na caixa escura; `	exttt` inline em Courier | .sty |
| Entrelinha | 1,5; simples em quadros, código, legendas e folha de rosto | abntex2 + .sty |
| Parágrafo | justificado, recuo 1,25 cm na 1.ª linha, sem espaço entre parágrafos | .sty |
| Número de página | canto superior direito, `\small`, sem cabeçalho de capítulo | .sty (`\pagestyle{uva}`) |
| Pré-textuais | contam, mas não mostram número; o texto começa na página 4 (capa, rosto, sumário) | abntex2 `\pretextual` |

## 2. Capa (`\imprimircapa`)

De cima para baixo, tudo centralizado exceto o bloco de alunos:

1. Logo da UVA (`figuras/logo-uva.jpg`), 7,5 cm de largura.
2. `UNIVERSIDADE VEIGA DE ALMEIDA`: negrito, 14 pt.
3. `CURSO DE <CURSO>`: negrito, 12 pt, maiúsculas.
4. `<AVALIAÇÃO> – <Disciplina>` (ex.: "AV1 – Compiladores"): negrito, 13 pt, caixa normal.
5. Bloco de alunos começando no meio da página, alinhado à esquerda: `**Aluno**: Nome abreviado` / `**Matrícula**: número`, repetido por aluno.
6. Título em maiúsculas, negrito 13 pt, espaço duplo; a quebra de linha é a do `\\` em `\titulo{}`.
7. No rodapé: `RIO DE JANEIRO – RJ` e o ano, negrito.

## 3. Folha de rosto (`\imprimirfolhaderosto`)

1. Nomes completos dos alunos, maiúsculas, sem negrito, no topo.
2. Título em maiúsculas, negrito 14 pt, entrelinha 1,5.
3. Natureza do trabalho, recuada da metade da mancha até a margem direita, justificada, espaço simples: "Trabalho apresentado à disciplina de X do curso de Y da Universidade Veiga de Almeida, como parte da avaliação Z, sob orientação do Prof. W." (gerado por `\disciplina`, `\curso`, `\avaliacao`, `\professor`; troque com `\naturezatrabalho{}` se o professor pedir outro texto).
4. Local e ano no rodapé, como na capa.

## 4. Sumário

`SUMÁRIO` centralizado, negrito. Entradas sem negrito, em maiúsculas (como digitadas nos títulos), com pontilhado até o número da página. Capítulos na margem ("1 INTRODUÇÃO"); seções recuadas 1 em ("3.1 ESCOLHA DO …"). Requer `sumario=tradicional` na classe; com a opção padrão do abntex2 (`abnt-6027-2012`) os números ganham recuo fixo largo e o visual diverge.

## 5. Títulos

| Nível | Aparência | Exemplo |
|---|---|---|
| `\chapter` | negrito 14 pt, maiúsculas, rente à margem, **sem quebrar página** | `2 LEXEMAS E TOKENS DA LINGUAGEM` |
| `\section` | negrito 13 pt, maiúsculas, recuo de 1,25 cm; a 2.ª linha alinha com o número | `3.2 LEITURA DO PROGRAMA FONTE …` |
| `\subsection` | negrito 12 pt, recuo de 1,25 cm, caixa normal ou maiúsculas, conforme o texto | `3.2.1 Detalhe` |
| `\subsubsection` | negrito itálico 12 pt | raro em trabalhos de disciplina |

As maiúsculas são digitadas, não automáticas: identificadores de código mantêm a grafia (`INTERFACE getToken() E A ESTRUTURA TOKEN`, `ESTRUTURA DO ARQUIVO domus.l`). Capítulos correm em sequência na mesma página, como no Word; não insira `\newpage` entre eles.

## 6. Quadros, código e figuras

Numeração contínua no documento (Quadro 1…9, Figura 1…4), não por capítulo.

**Quadro de dados** (`quadro` + `tabelauva`):

- legenda acima, centralizada, 10 pt: `Quadro 1 – Palavras-chave da linguagem Domus`;
- tabela na largura total, todas as bordas pretas finas;
- cabeçalho com fundo azul `#2E74B5`, texto branco em negrito, centralizado (`\cab{}`); a linha do cabeçalho termina com `\fimcab` (não `\\ \hline`), que desenha o traço de baixo com 1 pt: com 0,5 pt ele se funde ao azul em zoom de tela e o quadro parece sem separador;
- linhas de dados zebradas: 1.ª branca, 2.ª azul-claro `#DEEAF6`, alternando;
- texto das células 11 pt, espaço simples, alinhado à esquerda (coluna `L`; `C` centraliza);
- `Fonte: autores.` abaixo, centralizada, 10 pt (`\fonteautores` escolhe "autor."/"autores." pelo número de `\aluno`).

Colunas de larguras diferentes: `\begin{tabelauva}{|>{\hsize=.8\hsize}L|>{\hsize=1\hsize}L|>{\hsize=1.2\hsize}L|}` (os fatores somam o número de colunas).

**Quadro de código ou comandos** (`quadro` + `codigo`): mesma legenda e fonte; o conteúdo vai numa **caixa escura estilo VS Code Dark+** (fundo `#1E1E1E`, texto `#D4D4D4`, borda `#3C3C3C`, Inconsolata 10 pt), com realce de sintaxe quando houver `language=` (há `PythonVS` embutida; C, SQL, Java etc. usam as linguagens do `listings`). Saída de terminal e logs: sem `language=`. Sem numeração automática (`\begin{codigo}[numbers=left]` se precisar). Arquivo inteiro: `\lstinputlisting[style=uva,language=PythonVS]{src/arquivo.py}`.

> Desvio deliberado do modelo Word de referência, que usa Courier em caixa clara de borda preta, a pedido do usuário (set/2026). Para reproduzir o original ou imprimir em P&B: `\begin{codigo}[style=uvaclaro]`. Paleta completa e armadilhas: skill `abnt-latex`, `references/codigo-vscode.md`.

**Figura** (capturas de terminal, diagramas): `figure` com legenda acima (`Figura 1 – …`), imagem centralizada em `figuras/`, `\fonteautores` abaixo. Largura típica: `0.9\linewidth` para saídas de terminal altas, menor para imagens estreitas. Duas capturas lado a lado (como a Figura 2 do exemplo): duas `\includegraphics[width=0.49\linewidth]` na mesma linha.

Todo quadro e figura é citado no texto antes de aparecer ("O Quadro 1 traz…", "Na Figura 1 é apresentada…") e comentado depois quando for resultado.

## 7. Onde o modelo Word diverge da ABNT

O usuário pediu os dois: padrão visual do exemplo **dentro das regras ABNT**. Nos conflitos o `.sty` segue a ABNT (NBR 14724) e mantém o resto do visual:

| Elemento | Modelo Word | Adotado (ABNT) |
|---|---|---|
| Número nas pré-textuais | aparece na rosto e no sumário | oculto (contam, mas não aparecem) |
| Legenda de figura | abaixo da imagem | acima, `Fonte` abaixo |
| Separador da legenda | `Quadro 1: Título` | `Quadro 1 – Título` (travessão) |

Se o professor exigir o modelo literal, as trocas são pontuais: separador `\renewcommand{\ABNTEXcaptiondelim}{:~}`; legenda de figura abaixo movendo `\caption` para depois da imagem. Avise o usuário antes de sair da ABNT.

## 8. Ajustes finos

Alterações de visual vão no `.sty` do projeto (cópia local), nunca no `main.tex` espalhadas pelo texto. Posições verticais da capa/rosto estão em `\vspace{}` dentro de `\imprimircapa`/`\uva@rosto`; se um título de três linhas empurrar o bloco para outra página, reduza esses espaços ali. Cores em `\definecolor{uvaazul}` e `uvaazulclaro`.
