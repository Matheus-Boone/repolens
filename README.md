# RepoLens

> **A lente visual sobre qualquer repositório Git.**  
> Transforme seus arquivos `ROADMAP*.md` em um painel interativo de **Gráficos, Kanban bidirecional, Tabela de Pendências e Fases** — em **1 único arquivo HTML**, zero backend e 100% agnóstico de linguagem.

[![License: MIT](https://img.shields.io/badge/License-MIT-zinc.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Stack-Single%20HTML%20File-10b981.svg)](#como-usar-em-qualquer-projeto)
[![Live Demo](https://img.shields.io/badge/Demo-GitHub%20Pages-6366f1.svg)](https://matheus-boone.github.io/repolens/)

---

## Por que o RepoLens existe?

Na era dos agentes de IA, manter boards externos (Jira, Trello, Notion) sincronizados com o repositório virou retrabalho: o agente altera o código, mas o board fica desatualizado.

O **RepoLens** segue a arquitetura **Docs-as-a-Database**:
- A fonte única da verdade é o próprio `ROADMAP.md` versionado no Git.
- Humanos e agentes de IA leem e atualizam o mesmo arquivo Markdown.
- Você ganha visibilidade executiva e operacional instantânea sem servidor, sem build e sem vendor lock-in.

---

## Recursos

- **Design System Linear / Vercel Precision:** grafite neutro (`#09090B`), bordas hairline `1px`, sidebar fixa, ícones SVG (zero emojis) e alternância Dark/Light.
- **Hierarquia Módulo → Submódulo (`@sub:`):** árvore interativa na sidebar com progresso individual e drill-down instantâneo.
- **Rastreabilidade de Agentes de IA (`@agent:`):** identifique qual modelo (`Gemini 4 Neon`, `Claude Opus`, `Claude Sonnet`, `GPT`, etc.) está atuando em cada entrega, com badges por família, filtro e gráfico dedicado.
- **4 Visualizações Sincronizadas:**
  - **Visão Geral:** métricas contínuas, progresso por fase, donut de status, pendências por prioridade e alternância `Submódulos | Agentes | Áreas`.
  - **Kanban Interativo:** 6 colunas com drag-and-drop (grava o novo `@status:` direto no `.md` no modo Pasta Local) e botão `+ Adicionar` por coluna.
  - **Tabela de Pendências:** toggle `Apenas Pendentes`, ordenação por qualquer coluna e exportação **CSV / JSON**.
  - **Roadmap por Fases:** objetivos, barras de progresso e critérios de conclusão.
- **Criação Direta de Tarefas (`C`):** modal completo para adicionar tarefas e sub-tasks diretamente pela interface.

---

## Como usar em qualquer projeto (3 passos)

### 1. Adicione o RepoLens ao seu repositório
```bash
# Via Git Submodule (recomendado para puxar atualizações facilmente)
git submodule add https://github.com/Matheus-Boone/repolens.git tools/repolens

# Ou clone direto
git clone https://github.com/Matheus-Boone/repolens.git tools/repolens
```

### 2. Padronize seu `docs/ROADMAP.md`
```markdown
---
project: Meu Projeto
module: Core
color: "#6366f1"
---

## Fase 1 — Fundação
**Objetivo:** Colocar a arquitetura base em produção.

- [ ] **1.1 Autenticação RBAC** `@sub:Segurança` `@status:doing` `@prio:critica` `@area:backend` `@agent:Gemini 4 Neon` `@due:2026-12-20`
  - [x] Tela de login
  - [ ] Permissões por perfil
```
*(Veja todas as tags e regras em [`ROADMAP_SPEC.md`](ROADMAP_SPEC.md).)*

### 3. Abra o painel

- **Sem servidor (Chrome / Edge — recomendado):**
  1. Abra `tools/repolens/repolens.html` direto no navegador.
  2. Clique em **Conectar Pasta `docs/`** — ele lê todos os `ROADMAP*.md`, faz **auto-sync a cada 3s** e grava alterações do Kanban/Nova Tarefa direto no disco.
- **Via servidor HTTP local (qualquer navegador):**
  1. Crie `docs/roadmap.manifest.json`:
     ```json
     { "files": ["./ROADMAP.md"] }
     ```
  2. Rode `python -m http.server 8765` (ou `npx serve -l 8765`) na raiz do projeto e acesse:
     `http://127.0.0.1:8765/tools/repolens/repolens.html?manifest=../../docs/roadmap.manifest.json`

---

## Live Demo

Teste diretamente no navegador com os dados de exemplo em [`examples/`](examples/):  
👉 **https://matheus-boone.github.io/repolens/**

---

## Licença

MIT © [Matheus Boone](https://github.com/Matheus-Boone)
