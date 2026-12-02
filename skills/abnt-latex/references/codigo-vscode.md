# Caixas de código no estilo VS Code (tema escuro, Dark+)

Padrão desta skill para **qualquer trecho de código** em trabalho ABNT: caixa escura com realce de sintaxe parecido com o VS Code em modo noturno (tema *Dark+*, o padrão). Vale para o caminho A, B, C e para `article` manual. Se o modelo institucional proibir fundo escuro (impressão em P&B, por exemplo), avise o usuário e ofereça a variante clara no fim deste arquivo.

## Paleta (Dark+)

| Elemento | Cor | Hex |
|---|---|---|
| Fundo do editor | cinza quase preto | `#1E1E1E` |
| Texto padrão / variáveis | cinza claro | `#D4D4D4` |
| Palavras-chave (`def`, `import`, `class`, `SELECT`) | azul | `#569CD6` |
| Fluxo de controle (`if`, `for`, `return`, `try`) | magenta | `#C586C0` |
| Strings | laranja | `#CE9178` |
| Comentários | verde | `#6A9955` |
| Números | verde-claro | `#B5CEA8` |
| Funções / built-ins | amarelo | `#DCDCAA` |
| Tipos / classes | turquesa | `#4EC9B0` |
| Identificadores de variável | azul-claro | `#9CDCFE` |
| Números de linha | cinza | `#858585` |
| Borda / régua | cinza | `#3C3C3C` |

## Preâmbulo (pdfLaTeX, LuaLaTeX ou XeLaTeX)

```latex
\usepackage{xcolor}
\usepackage{listings}
\usepackage[most]{tcolorbox}   % breakable, skins, listings; permite caixa quebrar de página

% --- cores Dark+ ---
\definecolor{vsBg}{HTML}{1E1E1E}
\definecolor{vsFg}{HTML}{D4D4D4}
\definecolor{vsKeyword}{HTML}{569CD6}
\definecolor{vsControl}{HTML}{C586C0}
\definecolor{vsString}{HTML}{CE9178}
\definecolor{vsComment}{HTML}{6A9955}
\definecolor{vsNumber}{HTML}{B5CEA8}
\definecolor{vsFunc}{HTML}{DCDCAA}
\definecolor{vsType}{HTML}{4EC9B0}
\definecolor{vsVar}{HTML}{9CDCFE}
\definecolor{vsLine}{HTML}{858585}
\definecolor{vsBorder}{HTML}{3C3C3C}

% --- fonte monoespaçada: só uma das opções ---
% pdfLaTeX: \usepackage[varqu,scaled=0.95]{inconsolata}   % parecida com Consolas
% Lua/XeLaTeX (Windows): \setmonofont{Consolas}  ou  \setmonofont{Cascadia Code}[Scale=MatchLowercase]

% --- acentos em pdfLaTeX (UTF-8): sem isto, "ç" e "ã" em comentários/strings quebram ---
\lstset{
  literate=
    {á}{{\'a}}1 {é}{{\'e}}1 {í}{{\'i}}1 {ó}{{\'o}}1 {ú}{{\'u}}1
    {Á}{{\'A}}1 {É}{{\'E}}1 {Í}{{\'I}}1 {Ó}{{\'O}}1 {Ú}{{\'U}}1
    {â}{{\^a}}1 {ê}{{\^e}}1 {ô}{{\^o}}1 {ã}{{\~a}}1 {õ}{{\~o}}1
    {à}{{\`a}}1 {ç}{{\c c}}1 {Ç}{{\c C}}1
    {–}{{-}}1 {—}{{-}}1 {“}{{"}}1 {”}{{"}}1 {’}{{'}}1,
}
% (em Lua/XeLaTeX com fontspec o bloco literate é dispensável; use lstset{extendedchars=true} se preciso)

\lstdefinestyle{vscodedark}{
  backgroundcolor=\color{vsBg},
  basicstyle=\ttfamily\small\color{vsFg},   % \small = 10 pt; ABNT pede fonte menor que o corpo
  keywordstyle=\color{vsKeyword},
  keywordstyle={[2]\color{vsControl}},
  keywordstyle={[3]\color{vsFunc}},
  keywordstyle={[4]\color{vsType}},
  commentstyle=\color{vsComment}\itshape,
  stringstyle=\color{vsString},
  numberstyle=\tiny\color{vsLine},
  numbers=left,
  numbersep=8pt,
  showstringspaces=false,
  showspaces=false,
  tabsize=4,
  breaklines=true,
  breakatwhitespace=false,
  columns=fullflexible,     % com fonte monoespaçada real prefira columns=fixed
  keepspaces=true,
  aboveskip=0pt, belowskip=0pt,
  xleftmargin=0pt, framexleftmargin=0pt,
  captionpos=t,
}

% caixa: fundo escuro, cantos levemente arredondados, borda fina, pode quebrar de página
\tcbset{
  vscodebox/.style={
    enhanced, breakable,
    colback=vsBg, colframe=vsBorder, coltext=vsFg,
    boxrule=0.6pt, arc=2pt,
    left=6pt, right=6pt, top=5pt, bottom=5pt,
    boxsep=0pt,
    before skip=6pt, after skip=6pt,
  }
}
\newtcblisting{codigo}[1][]{vscodebox, listing only,
  listing options={style=vscodedark,#1}}
```

**Requisitos de build:** `listings` e `tcolorbox` (biblioteca `listings` já entra em `most`) são puro LaTeX, sem `-shell-escape` nem Python. Não use `minted` a menos que o usuário peça (exige Python/Pygments e `-shell-escape`, e costuma falhar em MiKTeX/Overleaf configurado sem isso).

## Linguagens

`listings` conhece Python, SQL, Java, C, C++, C#, R, Bash, HTML, XML, JavaScript etc. Realce de nível "VS Code" pede separar classes de palavras. Exemplo para **Python** (notebooks/big data):

```latex
\lstdefinelanguage{PythonVS}{
  morekeywords=[1]{def,class,import,from,as,lambda,None,True,False,self,with,in,is,not,and,or,pass,yield,global,nonlocal},
  morekeywords=[2]{if,elif,else,for,while,return,try,except,finally,raise,break,continue,assert},
  morekeywords=[3]{print,len,range,open,sum,min,max,sorted,enumerate,zip,map,filter,list,dict,set,tuple,str,int,float,read_csv,groupby,merge,agg},
  morekeywords=[4]{DataFrame,Series,SparkSession,Path,Exception,ValueError},
  sensitive=true,
  morecomment=[l]{\#},
  morestring=[b]",
  morestring=[b]',
  morestring=[s]{"""}{"""},
}
```

Uso: `\begin{codigo}[language=PythonVS]` … `\end{codigo}`. Para SQL use `language=SQL` (embutida) e, se quiser, `morekeywords=[2]{...}`. Para **JSON/YAML/log/saída de terminal** sem realce: `language={}` (o texto sai `#D4D4D4` sobre `#1E1E1E`).

Arquivo externo: `\lstinputlisting`, dentro de caixa: `\tcbinputlisting{vscodebox, listing file=script.py, listing options={style=vscodedark,language=PythonVS}}`.

## ABNT: legenda e fonte do código

A ABNT não define "listagem", mas o uso corrente (e as bibliotecas) trata código como ilustração/quadro:

- **Título acima**, fonte **abaixo**, como em figuras: `Código 1 – Leitura dos dados` … `Fonte: Elaborado pelo autor (2026).` Em abnTeX2 use `\begin{quadro}`-like via ambiente flutuante próprio ou apenas um parágrafo de legenda em espaço simples, não a legenda interna do `listings` (fica dentro da caixa escura e viola "título acima da ilustração").
- Legenda numerada e listada no sumário de ilustrações: declare `\newfloat`-equivalente do abnTeX2:

```latex
\newcommand{\codigoname}{Código}
\newfloat{codigofloat}{tbp}{loc}   % requer \usepackage{float} ou memoir (abnTeX2 já carrega)
\floatname{codigofloat}{\codigoname}
\newcommand{\listofcodigos}{\listof{codigofloat}{Lista de códigos}}
```

  e use `\begin{codigofloat}\caption{Leitura dos dados}\begin{codigo}[language=PythonVS] … \end{codigo}\fonte{Elaborado pelo autor.}\end{codigofloat}`. Se a base for `article` manual, use `\usepackage{caption}` + `\captionof{lstlisting}{...}` acima da caixa.
- Código em espaço **simples**, corpo `\small` (10 pt) ou `\footnotesize`; a caixa pode ocupar a largura do texto (respeita margens 3/2 cm da 14724).
- Trechos **curtos no meio do parágrafo**: `\lstinline` ou `\texttt`, sem caixa (`\lstinline[style=vscodedark]` tem fundo escuro inline: use só com `basicstyle` claro e `backgroundcolor=\color{vsBg}`; na dúvida `\texttt{}`).
- Sem legenda para trecho trivial (1-3 linhas) se o texto já o explica; nesse caso a caixa fica sem `\begin{codigofloat}`.
- Código longo (> 1 página): mande para **Apêndice** e cite no texto.

## Armadilhas

- `tcolorbox` + `listings` sem `[most]` (ou `\tcbuselibrary{listings,breakable,skins}`): `newtcblisting` e `breakable` indefinidos.
- **Não** use `frame=` do `listings` dentro de `tcblisting`: dupla borda. A borda é do `tcolorbox`.
- Números de linha em `listings` sem `numbersep`: encostam no código. Já tratado acima; remova `numbers=left` para trechos curtos.
- `columns=fullflexible` com fonte monoespaçada de largura fixa distorce alinhamento; com `inconsolata`/Consolas prefira `columns=fixed`.
- Aspas curvas ou `–` colados do Word/PDF quebram compilação: o `literate` acima cobre os comuns; senão substitua no código-fonte.
- `#` e `%` dentro de `\lstinline` em argumento de outro comando: use `\lstinline|...|` com delimitador.
- Hífen virando traço longo (`a — b` no lugar de `a - b`): o `listings` só imprime `-` como hífen quando reconhece a fonte como `\ttfamily`; com `basicstyle=\fontfamily{zi4}\selectfont` (ou outra troca direta de família) ele usa o sinal de menos matemático. Acrescente `{-}{{-}}1` ao `literate`.
- `commentstyle=\itshape` com Inconsolata: a `zi4` não tem itálico (aviso `Font shape T1/zi4/m/it undefined`) e caracteres especiais nos comentários caem numa fonte bitmap Type 3. Com `inconsolata`, tire o `\itshape` (visualmente não muda nada).
- Texto **claro sobre fundo escuro** some em PDF impresso em preto e branco ou com "economia de tinta". Avise se o trabalho será impresso; ofereça a variante clara abaixo.
- Contraste/acessibilidade: as cores Dark+ passam contraste AA sobre `#1E1E1E`, exceto o cinza dos números de linha (decorativo).

## Variante clara (Light+), se o trabalho for impresso

Troque só as cores: fundo `#FFFFFF` (ou `#F3F3F3` na caixa com borda `#CCCCCC`), texto `#000000`, keyword `#0000FF`, control `#AF00DB`, string `#A31515`, comment `#008000`, number `#098658`, function `#795E26`, type `#267F99`, variable `#001080`, linhas `#237893`.

## Conferir depois do build

1. Fundo escuro contínuo, sem faixas brancas entre linhas ou nas quebras de página (`breakable` + `enhanced`).
2. Acentos e cedilha corretos; nenhum `Missing character` no log.
3. Nenhum `Overfull \hbox` grande dentro da caixa (`breaklines=true` está ativo).
4. Legenda acima, "Fonte:" abaixo, item na lista de ilustrações/códigos.
5. Texto do PDF legível ao imprimir em cinza (se aplicável).
