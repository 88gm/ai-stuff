---
name: trabalho-uva
description: Gera trabalhos acadêmicos da Universidade Veiga de Almeida (UVA) em PDF via LaTeX, nas normas ABNT e no padrão visual da UVA (capa com logo, folha de rosto, sumário, quadros com cabeçalho azul, código em caixa escura estilo VS Code). Use sempre que o usuário pedir para fazer, escrever, montar, gerar, formatar ou converter um trabalho, relatório, AV1/AV2/APS, atividade avaliativa ou documentação de projeto de disciplina da UVA ou da faculdade/universidade dele, ou pedir "o PDF do trabalho", "documento de entrega", "no modelo da UVA", "igual ao trabalho de compiladores" — mesmo que não diga LaTeX nem ABNT. Carrega junto as skills `latex` (build e erros) e `abnt-latex` (normas).
---

# Trabalhos da UVA em LaTeX

Esta skill produz o PDF de entrega de um trabalho de disciplina da UVA. Ela se apoia em duas outras e não repete o que elas dizem:

- **`latex`**: build, leitura de log, erros, escapes, boas práticas de marcação.
- **`abnt-latex`**: normas (citações NBR 10520, referências NBR 6023, estrutura NBR 14724), abntex2cite, `.bib`.

Carregue as duas com a ferramenta Skill antes de escrever. O que é específico da UVA (capa, folha de rosto, visual dos quadros, títulos) está pronto em `assets/uva-trabalho.sty`; o seu trabalho é **preencher o conteúdo com qualidade**, não reinventar o layout.

## Arquivos da skill

| Arquivo | Para quê |
|---|---|
| `assets/uva-trabalho.sty` | todo o padrão visual (fontes, títulos, capa, rosto, sumário, quadros, código) sobre a classe abntex2 |
| `assets/modelo-uva.tex` | esqueleto do `main.tex` com todos os comandos em uso; comece sempre por ele |
| `assets/logo-uva.jpg` | logo da capa; vai em `figuras/` |
| `assets/referencias.bib` | exemplo de `.bib` no formato abntex2cite |
| `references/padrao-visual.md` | especificação medida do trabalho de referência, divergências Word × ABNT, como ajustar |
| `references/exemplo/pagina-*.png` | páginas do trabalho original (AV1-Compiladores) para comparação visual |

## 1. Levantar os dados

Colete antes de escrever, olhando primeiro o que já existe (memórias do projeto, enunciado em PDF/DOCX na pasta, README, trabalhos anteriores, código-fonte). Pergunte, numa única mensagem, só o que faltar:

| Dado | Comando no `main.tex` | Observação |
|---|---|---|
| Disciplina | `\disciplina{Compiladores}` | capa: "AV1 – Compiladores" |
| Avaliação | `\avaliacao{AV1}` | AV1, AV2, APS… como no enunciado |
| Professor(a) | `\professor{o}{Nome}` | `{a}` gera "da Profa." |
| Alunos | `\aluno[Aluna]{Nome completo}{Nome abreviado}{Matrícula}` | um por aluno; o abreviado vai na capa (ex.: "Gabriel Marques dos S. Silva"), o completo na folha de rosto |
| Título | `\titulo{Linha um\\linha dois}` | caixa normal; o `.sty` põe em maiúsculas; `\\` controla a quebra na capa |
| Curso | `\curso{...}` | padrão: Ciência da Computação |
| Ano | `\data{2026}` | padrão: ano corrente |

Também entenda **o que o enunciado pede**: cada item exigido pelo professor deve virar um capítulo ou seção identificável, para que quem corrige ache cada requisito no sumário.

## 2. Montar o projeto

Crie uma pasta para o documento (ex.: `documento/` ao lado do código, ou a que o usuário indicar) com:

```
documento/
├── main.tex            ← cópia de assets/modelo-uva.tex
├── uva-trabalho.sty    ← cópia de assets/uva-trabalho.sty
├── referencias.bib     ← só se houver citações
└── figuras/
    └── logo-uva.jpg    ← cópia de assets/logo-uva.jpg
```

Copie o `.sty` para o projeto em vez de referenciar a pasta da skill: o trabalho precisa compilar sozinho na máquina de um colega e continuar igual se a skill mudar. No Windows, ponha todo caminho entre aspas duplas (há espaços e acentos, como em `Área de Trabalho`).

## 3. Escrever o conteúdo

Estrutura típica de trabalho de disciplina (adapte ao enunciado):

1. `INTRODUÇÃO`: o que foi feito, com que tecnologia, em 1 a 3 parágrafos.
2. Capítulos de fundamentação/especificação pedidos pelo enunciado, com quadros para tabelas de dados.
3. `ESTRATÉGIA`/`DESENVOLVIMENTO`: decisões e por quê, com seções curtas.
4. `COMO COMPILAR E EXECUTAR`, quando houver código: comandos num quadro de código.
5. `RESULTADOS`: execuções reais com o comentário do que cada uma demonstra; um quadro-síntese esperado × obtido fecha bem.
6. `CONCLUSÃO` se o enunciado pedir ou o texto precisar; `REFERÊNCIAS` se houver citação.

Regras de escrita, que são o que faz o trabalho parecer do padrão:

- **Títulos em maiúsculas digitadas**: `\chapter{ESTRATÉGIA ADOTADA NO DESENVOLVIMENTO}`, `\section{INTERFACE getToken() E A ESTRUTURA TOKEN}`. Nomes de código mantêm a grafia. Não use `\newpage` entre capítulos: eles correm em sequência, como no original.
- **Texto impessoal e direto**: "Optou-se pelo flex…", "O Quadro 1 traz…". Parágrafos curtos; cada um diz uma coisa. Sem enchimento nem autoelogio.
- **Todo quadro e figura é anunciado no texto antes** ("O Quadro 3 traz os comandos") **e comentado depois** quando mostra resultado ("A Figura 2 confirma o esperado: …"), com `\ref{}`.
- **Tabela de dados → `quadro` + `tabelauva`**; **código, comandos ou saída de terminal → `quadro` + `codigo`**; **captura de tela → `figure`**. Sintaxe completa e exemplos em `assets/modelo-uva.tex` e `references/padrao-visual.md` §6. Toda ilustração termina com `\fonteautores`, ou `\fonte{...}` se veio de outra obra.
- **Resultados verdadeiros.** Não invente saídas de programa, números ou referências. Se o trabalho mostra execuções, rode o programa e cole a saída real num quadro `codigo` (ou use as capturas que o usuário forneceu em `figuras/`). Se não der para rodar, deixe um marcador visível (`\textbf{[INSERIR SAÍDA REAL]}`) e avise.
- **Escapes**: `_ % & # $ { }` no texto corrido precisam de barra (`TK\_ID`); dentro de `codigo` não. Esse é o erro de compilação mais comum ao colar nomes de token e caminhos.
- Citações e referências: siga a skill `abnt-latex` (abntex2cite já está no modelo). Sem citações, remova `\bibliography` e o `\usepackage[alf]{abntex2cite}` pode ficar.

## 4. Compilar

```
latexmk -pdf -interaction=nonstopmode -file-line-error "main.tex"
```

Nesta máquina (MiKTeX no Windows) o `latexmk` precisa de Perl; o Strawberry Perl já foi instalado. Se aparecer "could not find the script engine 'perl'", a alternativa é `pdflatex` duas vezes (com `bibtex main` entre elas se houver referências). Diagnóstico de erros: skill `latex`.

"Compilou" só vale com: nenhum erro `!`, nenhum `??` ou referência indefinida após a segunda passada, nenhum `Overfull \hbox` causado por você. O aviso `Name 'brazil' is deprecated` do babel é esperado e inofensivo.

## 5. Conferir o visual

Renderize e olhe as páginas; é a única forma de ver capa, quadros e quebras:

```
pdftoppm -r 60 -png "main.pdf" "pagina"
```

Leia as imagens e compare com `references/exemplo/` (capa `pagina-1`, rosto `-2`, sumário `-3`, texto `-4`, `-7`, `-9`). Confira:

- capa e rosto em uma página cada, sem número; título com a quebra desejada;
- sumário com todos os capítulos/seções e páginas coerentes; texto começa na página 4;
- quadros com cabeçalho azul, zebra e fonte; nenhum quadro cortado ou vazando a margem;
- figuras legíveis (saída de terminal com letra pequena demais → aumente a largura ou divida);
- nenhuma página quase vazia por float empurrado: troque `[htb]` por `[!htb]` ou mova o parágrafo, não use `\newpage`.

## 6. Entregar

Informe o caminho do PDF e o que ficou pendente (marcadores, dados que você presumiu). Não faça commit sem pedido. Se o usuário quiser mudar o visual (outra cor, legenda no estilo do Word), altere a cópia local do `.sty`, conforme `references/padrao-visual.md` §7–8.

## Padrão × ABNT

O padrão visual é o do trabalho AV1-Compiladores, e a ABNT prevalece onde ele diverge: pré-textuais sem número visível, legenda de figura **acima**, separador "–" na legenda. Se o professor exigir o modelo literal, veja `references/padrao-visual.md` §7 e avise o usuário da troca.
