# Citações e referências: abntex2cite × biblatex-abnt

## Sumário
1. Como escolher
2. abntex2cite (BibTeX)
3. biblatex-abnt (Biber)
4. Escrevendo o `.bib`
5. Sistemas autor-data × numérico
6. Correções frequentes

## 1. Como escolher

| Critério | abntex2cite | biblatex-abnt |
|---|---|---|
| Backend | BibTeX (`\bibliography`) | **Biber** obrigatório (`\addbibresource`) |
| Versões exigidas | qualquer TeX Live/MiKTeX atual | biblatex ≥ 3.8, biber ≥ 2.8 (mantenha ambos atualizados e em versões compatíveis entre si) |
| Estilos | `alf` (autor-data), `num` | `abnt` (alf), `abnt-numeric`, `abnt-ibid` (notas de rodapé com ibid/op. cit.) |
| Padrão de escolha | trabalhos que seguem o modelo canônico | necessidade de `\textcite`, notas ibid, ajustes de nomes |

Nunca carregue os dois. Trocar exige mudar preâmbulo e comandos de citação.

## 2. abntex2cite

```latex
\usepackage[alf]{abntex2cite}          % ou [num] ou [num,overcite]
% ...
\bibliography{referencias}             % no fim, após \postextual
```
Opções úteis: `recuo=1cm`, `bibjustif` (justificado), `abnt-emphasize=bf`, `abnt-etal-list=3` (0 a 5), `abnt-etal-text=it`, `abnt-repeated-author-omit=yes` (traço para autor repetido), `abnt-missing-year=sd`, `abnt-thesis-year=title`, `abnt-full-initials=yes`, `abnt-url-package=url`. Mudança no meio do documento: `\citeoption{abnt-full-initials=yes}`.

Comandos:
```latex
\cite{k}  \cite[p.~23]{k}   % (SOBRENOME, 2020, p. 23)
\citeonline{k}              % Sobrenome (2020): autor integrado ao texto
\citeauthor{k}  \citeyear{k}  \citeauthoronline{k}
\apud{original}{citado}     % citação de citação (só alf)
\citebrackets[]  % só num: [1]   ()  (1)   {}  ¹ (sobrescrito)
```
Ciclo completo (sem `latexmk`): `pdflatex` → `bibtex` → `pdflatex` ×2.
Limitação: sobrenome em maiúsculas na citação (10520:2002); não há opção para o formato 2023 (issue aberta no repositório).

## 3. biblatex-abnt

```latex
\usepackage[style=abnt, backend=biber]{biblatex}   % opções extras: ver abaixo
\addbibresource{referencias.bib}
% no fim:
\printbibliography[heading=abnt]                   % ver correção do título abaixo
```
Opções do estilo: `ittitles`, `justify`, `indent`, `accite`/`sccite`/`scbib` (capitalização de nomes: teste o efeito e confira a saída), `pretty` (liga as cinco primeiras), `giveninits`, `extrayear` (2017a, 2017b), `nosl`/`nosn`/`noslsn` (oculta [s.l.]/[s.n.]), `repeatfields`, `repeattitles`, `backref`, `comp` (numérico).

Comandos:
```latex
\cite[p.~23]{k}  \textcite{k}  \apud{original}{citado}
\citeauthor{k}  \citeyear{k}  \citetitle{k}
\footcite[nota][]{k}                 % com abnt-ibid: "id.", "ibid.", "op. cit.", "loc. cit."
\supercite{k}                        % abnt-numeric
```
Campos: `urldate` (data de acesso, formato `AAAA-MM-DD`), `pagetotal` (ex.: "347 f." em teses), `location`, `organization` (autor institucional), `eventtitle`, `eventyear`, `type`, `bookpagination`. Volumes: use `crossref`.
Partículas ("de", "da"): em "de Brito Alves" o "de" força o que segue como sobrenome; confira a saída de nomes compostos e sufixos (Junior, Neto): há issues abertas.

### Título "Bibliografia" em vez de "Referências" (abntex2 + biblatex)
A classe usa `\bibname`, que o biblatex ignora (issue #200 do abnTeX2). Correção:
```latex
\addto\captionsbrazil{\providecommand*{\refname}{Referências}}
\defbibheading{abnt}[\refname]{%
  \chapter*{#1}\bibmark
  \phantomsection
  \addcontentsline{toc}{chapter}{\texorpdfstring{\MakeTextUppercase{#1}}{#1}}%
  \prebibhook}
```
Chame com `\printbibliography[heading=abnt]`. Se `\bibmark`/`\prebibhook` não existirem na versão instalada, remova essas linhas e teste; não copie sem compilar.

### Sobrenome só com iniciais maiúsculas (10520:2023)
```latex
\renewcommand*{\mkbibnamefamily}[1]{#1}   % preâmbulo, depois de carregar biblatex
```
Vem de relato no fórum do abnTeX2, não é opção oficial: valide na saída (o efeito atinge também a lista de referências, que na 6023 ainda usa caixa alta no sobrenome de entrada; se quebrar, restrinja com `\DeclareNameFormat` só para citações).

## 4. Escrevendo o `.bib`

```bibtex
@book{silva2020,
  author    = {Silva, José Francisco and Barbosa{ }Neto, Ana},
  title     = {O {SAEB} e a avaliação da educação básica},
  edition   = {2},
  address   = {São Paulo},          % biblatex: location = {São Paulo}
  publisher = {Atlas},
  year      = {2020},
}
@misc{ibge2011,
  author       = {{Instituto Brasileiro de Geografia e Estatística}},
  title        = {Censo demográfico 2010},
  year         = {2011},
  url          = {https://www.ibge.gov.br},
  urlaccessdate = {12.6.2025},       % abntex2cite; biblatex: urldate = {2025-06-12}
}
```
Regras: sigla protegida por chaves `{SAEB}`; autor institucional em chaves duplas `{{IBGE}}` (ou use `organization` no biblatex); sobrenome composto `Barbosa{ }Neto` ou `Barbosa Neto, José`; acentos maiúsculos no início: `{\'I}talo`, `A{\c c}{\~a}o` quando a saída do abntex2cite converte para caixa alta e quebra o acento (com Biber/UTF-8 isso costuma não ocorrer); `urlaccessdate` do abntex2cite aceita `d.m.aaaa` sem zero à esquerda (conforme FAQ do abnTeX2).
Tipos usuais: `@book`, `@article`, `@inproceedings`, `@mastersthesis`, `@phdthesis`, `@techreport`, `@misc`/`@online`. Em abntex2cite há ainda `@monography`.
Consistência: chave estável, um padrão de autores (`and`), `year` sempre presente (senão sai [s.d.]).

## 5. Autor-data × numérico

- Autor-data (`alf`, `abnt`): notas de rodapé livres para explicações.
- Numérico (`num`, `abnt-numeric`): **não combine com notas de rodapé** de citação (regra da NBR 10520); numeração consecutiva por ordem de aparição, não reinicia por página.

Um sistema por documento. Se o usuário não escolheu, use autor-data.

## 6. Correções frequentes

| Sintoma | Causa provável | Correção |
|---|---|---|
| Referências não aparecem / `[?]` | Ciclo incompleto ou backend errado | `latexmk`; biblatex-abnt exige Biber |
| "Bibliografia" no título | biblatex ignora `\bibname` | `heading=abnt` acima |
| Acento errado em caixa alta (abntex2cite) | BibTeX maiusculiza o nome | `{\'I}talo`; ou trocar para Biber |
| Sigla vira minúscula | BibTeX baixa caixa do título | `{SIGLA}` |
| Sobrenome composto vira "Neto, B." | Parser de nomes | `Barbosa{ }Neto` |
| Data de acesso ausente | Campo errado | `urlaccessdate` (abntex2cite) / `urldate` (biblatex) |
| URL longa estoura margem | Sem quebra | veja `armadilhas.md` |
