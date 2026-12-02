<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:6d28d9,100:06b6d4&height=220&section=header&text=ai-stuff&fontSize=72&fontColor=ffffff&fontAlignY=38&animation=fadeIn&desc=Marketplace%20pessoal%20de%20skills%2C%20rules%2C%20MCPs%20e%20harness%20engineering&descSize=18&descAlignY=60" alt="ai-stuff" width="100%"/>

<a href="https://github.com/88gm/ai-stuff">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&pause=1200&color=A78BFA&center=true&vCenter=true&width=640&lines=Skills+para+Claude+Code+e+agentes;Rules+e+conven%C3%A7%C3%B5es+reutiliz%C3%A1veis;MCP+servers+e+integra%C3%A7%C3%B5es;Artefatos+de+harness+engineering" alt="Typing SVG" />
</a>

<br/>

![Skills](https://img.shields.io/badge/skills-3-6d28d9?style=for-the-badge&logo=anthropic&logoColor=white)
![Claude Code](https://img.shields.io/badge/Claude_Code-compatible-d97757?style=for-the-badge&logo=claude&logoColor=white)
![LaTeX](https://img.shields.io/badge/LaTeX-008080?style=for-the-badge&logo=latex&logoColor=white)
![Status](https://img.shields.io/badge/status-em_evolu%C3%A7%C3%A3o-06b6d4?style=for-the-badge)
![Made in Brazil](https://img.shields.io/badge/feito_no-Brasil-009c3b?style=for-the-badge)

</div>

---

## ✨ Sobre

Repositório pessoal que funciona como um **marketplace** de tudo que turbina o trabalho com agentes de IA: skills, rules, servidores MCP e demais artefatos de *harness engineering*. A ideia é manter tudo versionado, documentado e fácil de instalar em qualquer máquina.

## 🧭 Roadmap do catálogo

| Categoria | Descrição | Status |
|:--|:--|:--:|
| 🧠 **Skills** | Pacotes de instruções, scripts e referências carregados sob demanda | ✅ Disponível |
| 📏 **Rules** | Regras globais e por projeto (`CLAUDE.md`, convenções, caminhos) | 🚧 Em breve |
| 🔌 **MCPs** | Configurações de servidores MCP e integrações | 🚧 Em breve |
| 🧰 **Harness** | Hooks, subagentes, comandos e automações | 🚧 Em breve |

## 📦 Skills disponíveis

| Skill | O que faz | Stack |
|:--|:--|:--|
| [`latex`](./skills/latex) | Escrever, compilar, depurar e revisar LaTeX em qualquer projeto: erros de log, bibliografia, tabelas, figuras e toolchain (`latexmk`, `biber`, `pandoc`). Inclui script de build. | ![LaTeX](https://img.shields.io/badge/-LaTeX-008080?logo=latex&logoColor=white) ![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white) |
| [`abnt-latex`](./skills/abnt-latex) | Trabalhos acadêmicos brasileiros nas normas **ABNT** com `abnTeX2`: citações (NBR 10520), referências (NBR 6023), estrutura (NBR 14724) e caixas de código. Complementa a skill `latex`. | ![ABNT](https://img.shields.io/badge/-ABNT-0f172a) ![abnTeX2](https://img.shields.io/badge/-abnTeX2-008080) |
| [`trabalho-uva`](./skills/trabalho-uva) | Gera PDFs de trabalhos da **UVA** no padrão visual da universidade: capa com logo, folha de rosto, sumário, quadros e código estilo VS Code. Traz template `.tex`, `.sty` e exemplos. | ![LaTeX](https://img.shields.io/badge/-LaTeX-008080?logo=latex&logoColor=white) |

> 💡 `trabalho-uva` depende de `latex` e `abnt-latex`. Instale as três juntas.

## 🚀 Instalação

Cada skill é uma pasta autocontida com um `SKILL.md`. Basta copiá-la para o diretório de skills do Claude Code.

**Global** (todas as conversas):

```bash
git clone https://github.com/88gm/ai-stuff.git
cp -r ai-stuff/skills/latex ai-stuff/skills/abnt-latex ai-stuff/skills/trabalho-uva ~/.claude/skills/
```

**Por projeto**:

```bash
cp -r ai-stuff/skills/latex ai-stuff/skills/abnt-latex ai-stuff/skills/trabalho-uva ./.claude/skills/
```

<details>
<summary><b>🪟 Windows (PowerShell)</b></summary>

```powershell
git clone https://github.com/88gm/ai-stuff.git
Copy-Item -Recurse "ai-stuff\latex", "ai-stuff\abnt-latex", "ai-stuff\trabalho-uva" "$env:USERPROFILE\.claude\skills\"
```

</details>

## 🗂️ Estrutura

```text
ai-stuff/
├── skills/            # skills para Claude Code e agentes
│   ├── abnt-latex/    # normas ABNT em LaTeX
│   ├── latex/         # build, erros e idiomas LaTeX
│   └── trabalho-uva/  # template e padrão visual UVA
├── rules/             # (em breve) regras globais e por projeto
├── mcps/              # (em breve) configurações de servidores MCP
└── harness/           # (em breve) hooks, subagentes e automações
```

## 🧩 Anatomia de uma skill

```text
minha-skill/
├── SKILL.md           # frontmatter (name, description) + instruções
├── references/        # documentação carregada sob demanda
├── scripts/           # automações executáveis
└── assets/            # templates e arquivos estáticos
```

O campo `description` do frontmatter define **quando** a skill é acionada; o corpo do `SKILL.md` define **como** ela atua.

## 🤝 Contribuindo

Repositório de uso pessoal, mas sugestões e issues são bem-vindas.

---

<div align="center">

Feito com ☕ e Claude Code por [**@88gm**](https://github.com/88gm)

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:06b6d4,50:6d28d9,100:0f172a&height=100&section=footer" alt="" width="100%"/>

</div>
