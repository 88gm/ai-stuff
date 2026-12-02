# Normas ABNT: edições e impacto no LaTeX

Conteúdo de pesquisa (fontes secundárias: bibliotecas universitárias e README do abnTeX2). O texto oficial das normas é pago (ABNT Catálogo / Target GEDWeb); quando a decisão depender de uma regra fina, peça ao usuário o manual da instituição em vez de afirmar.

## Sumário
1. Edições vigentes vs. implementadas
2. NBR 14724:2024 (trabalhos acadêmicos)
3. NBR 10520:2023 (citações)
4. NBR 6023:2025 (referências)
5. Impacto por caminho técnico
6. Fontes

## 1. Edições vigentes vs. implementadas

| Norma | Tema | Vigente | abnTeX2 1.9.7 |
|---|---|---|---|
| 14724 | Trabalhos acadêmicos | 2024 (16/12/2024) | 2011 |
| 10520 | Citações | 2023 (jul/2023) | 2002 |
| 6023 | Referências | 2025 (21/05/2025), 3ª ed.; anterior 2018 | 2002 |
| 6022 | Artigo científico | 2018 | 2018 |
| 6024 | Numeração progressiva | 2012 | 2012 |
| 6027 | Sumário | 2012 | 2012 |
| 6028 | Resumo | 2003 (título atualizado: "Resumo, resenha e recensão") | 2003 |
| 6034 | Índice | 2004 | 2004 |
| 10719 | Relatório técnico | 2015 | 2015 |
| 15287 | Projeto de pesquisa | 2011 | 2011 |

Confirme a vigência antes de citar em texto para o usuário: normas são revisadas e a data de "hoje" pode ter avançado.

## 2. NBR 14724:2024: mudanças relevantes (2011 → 2024)

Margens (3/3/2/2 cm), fonte 12 pt e entrelinha 1,5 **não mudaram**. Mudanças cirúrgicas:

- **Terminologia**: o trabalho não é dividido em "capítulos", e sim em **seções**.
- **Ficha catalográfica**: referência ao AACR2 removida ("conforme código de catalogação vigente"). Verso da folha de rosto **não é contado nem numerado**. Em formato **eletrônico**, os dados de catalogação vêm **logo após a folha de rosto**, como página independente.
- **Paginação**: pré-textuais contadas, não numeradas.
- **Espaçamento simples** também para títulos e fontes de ilustrações e tabelas.
- **Fonte de ilustração própria**: "Elaborado pelo próprio autor", "Elaboração própria" ou "O próprio autor".
- Seção primária deve começar em página ímpar (frente) em impressão frente e verso; nova página se for só frente.
- Dedicatória e epígrafe: alinhadas da margem central à direita, na parte inferior da página.
- Apêndice/anexo: títulos em caixa alta e travessão (—) em vez de hífen nos exemplos; referências a anexos podem ir em nota de rodapé ou lista própria.
- Lista de tabelas identificada como título sem indicativo numérico; pontilhado entre título e página nas listas.
- Fórmulas podem ser referidas só pelo número depois da primeira menção.
- Epígrafe de seção deve obedecer à NBR 10520.

Itens de fonte única ou inferidos (verifique no manual da instituição): posição exata de dedicatória/epígrafe, pontilhado nas listas.

## 3. NBR 10520:2023 (citações)

Vigente desde 19/07/2023; alinhada à NBR 6023.

- **Autoria pessoal entre parênteses**: sobrenome **só com inicial maiúscula**: `(Silva, 2019, p. 1)`, não `(SILVA, 2019, p. 1)`.
- **Autoria institucional**: caixa normal, siglas em maiúsculas: `(Organização Mundial da Saúde, 2010, p. xi)`, `(IBGE, 2011, p. 3)`.
- **Quatro ou mais autores**: permitido `Silva et al.`, com padrão único no documento.
- **Citação direta**: indicar localização (`p.`, `local.` em e-book); sem paginação: `(Brasil, 1998, cap. V, art. 49, inc. I)`.
- **Citação longa** (>3 linhas): recuo de 4 cm passa a ser **recomendado**, fonte menor, espaço simples, sem aspas.
- **Pontuação**: o ponto final fecha a frase, não a citação.
- Material informal (aula, pesquisa em andamento): mencionar no texto ou em nota.

## 4. NBR 6023:2025 (referências)

3ª edição, publicada em 21/05/2025; foco em fontes online, mídias sociais, podcasts e audiovisual, autoria institucional e elementos eletrônicos (DOI).

- Entrevistado de podcast passa a ser a entrada principal (autor).
- "ca." em itálico, como as demais expressões latinas.
- Referencia a NBR 10520:2023 para citações.

Sem acesso ao texto oficial não afirme regras finas (como usar ou não `<url>`, ordem de DOI/URL); os estilos LaTeX existentes seguem a edição de 2002.

## 5. Impacto por caminho técnico

| Item | abntex2 + abntex2cite | abntex2 + biblatex-abnt | abnt2025-latex |
|---|---|---|---|
| Layout 14724:2011 | sim | sim | 2024 (declarado) |
| Citações 10520:2002 (SOBRENOME) | sim | sim (padrão) | 2023 (declarado) |
| Sobrenome só com iniciais (2023) | **não tem opção**; issue aberta sem implementação | ajustar com biblatex (`\mkbibnamefamily`), testar | declarado |
| Referências 6023:2002 | sim | sim | 2018 (declarado) |
| Referências 6023:2025 | não | não | não |

Consequências para o agente:
1. Se a instituição exige 2023/2024/2025, diga ao usuário que abnTeX2/abntex2cite não cobrem tudo e ofereça: (i) biblatex-abnt com ajuste dos nomes, (ii) `abnt2025-latex` (imaturo), (iii) ajuste manual pontual da classe. Não prometa conformidade total.
2. Se a instituição aceita a versão antiga, use abnTeX2 padrão e não altere o estilo das citações.
3. Ajuste de nomes em biblatex (do fórum do abnTeX2; teste no documento): `\renewcommand*{\mkbibnamefamily}[1]{#1}` no preâmbulo.

## 6. Fontes

- abnTeX2 (README, wiki DetalhamentoRequisitos, FAQ): https://github.com/abntex/abntex2
- biblatex-abnt: https://github.com/abntex/biblatex-abnt
- CTAN abntex2 (1.9.7): https://ctan.org/pkg/abntex2
- Comparativo 14724:2011 × 2024: http://bibliodados.blogspot.com/2024/12/comparativo-da-abnt-nbr-147242011-e.html
- Mudanças 14724:2024 (UFMG): https://sites.arq.ufmg.br/biblioteca/wp-content/uploads/2025/03/NBR-14724-2024_principais-mudan%C3%A7as-1.pdf
- NBR 10520:2023 (Unifor): https://unifor.br/web/bibliotecaunifor/abnt-nbr-10520-2023-saiba-o-que-mudou-com-a-atualizacao-da-norma-de-citacoes
- NBR 6023:2025 (UFU): https://bibliotecas.ufu.br/acontece/2025/07/atualizacao-da-norma-de-elaboracao-de-referencias-abnt-nbr-6023
- Thread abntex2 sobre 10520:2023: https://groups.google.com/g/abntex2/c/yQ-AgdE9338
- abnt2025-latex: https://github.com/lucas-cirilo/abnt2025-latex
