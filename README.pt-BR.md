<div align="center">

# RepoLens

### A lente visual sobre qualquer repositório Git — Roadmap, Kanban e Analytics *Docs-as-a-Database* em 1 arquivo HTML.

[English](README.md) · [Português (BR)](README.pt-BR.md)

[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-6366f1?style=for-the-badge)](https://matheus-boone.github.io/repolens/)
[![Single HTML File](https://img.shields.io/badge/Stack-1%20Arquivo%20HTML-10b981?style=for-the-badge)](#início-rápido-em-3-passos)
[![AI & Language Agnostic](https://img.shields.io/badge/Agnóstico-IA%20%26%20Linguagem-f59e0b?style=for-the-badge)](#100-agnóstico-de-ia-e-de-linguagem)
[![License: MIT](https://img.shields.io/badge/License-MIT-71717a?style=for-the-badge)](LICENSE)

<br />

![RepoLens — Visão Orbital](assets/screenshots/01-orbital.png)

</div>

---

## Por que o RepoLens existe?

Na era do desenvolvimento assistido por **Agentes de IA**, o maior gargalo deixou de ser escrever código — passou a ser **manter visibilidade real do que está pronto, do que está travado e de qual agente está atuando em quê**.

Ferramentas externas (Jira, Trello, Asana, Notion) criam um **segundo banco de dados desconectado do Git**: o agente altera o código no repositório, mas o board fica desatualizado.

O **RepoLens** inverte essa lógica com a arquitetura **Docs-as-a-Database**:

- **Fonte única da verdade no Git:** seus arquivos `ROADMAP*.md` continuam versionados ao lado do código.
- **Zero backend, zero build, zero `node_modules`:** toda a aplicação vive em **um único arquivo (`repolens.html`)**.
- **Leitura e escrita bidirecional no disco:** no Chrome/Edge (via *File System Access API*), basta conectar a pasta `docs/` — arrastar cards no Kanban ou criar novas tarefas (`C`) grava direto no arquivo `.md`, com auto-sync a cada 3 segundos.

---

## 100% Agnóstico de IA e de Linguagem

O RepoLens não depende de nenhuma stack, framework ou provedor de IA específico:

- **Funciona com qualquer linguagem ou arquitetura:** Rust (workspaces/crates), Ruby on Rails, Python, Node.js, TypeScript, Go, PHP, Java, C#, monorepos ou microserviços.
- **Funciona com qualquer agente de IA:** Antigravity (Gemini), Claude Code (Opus/Sonnet), OpenAI Codex / GPT, Cursor, Windsurf, GitHub Copilot — qualquer agente capaz de ler e editar Markdown já opera nativamente com o RepoLens.
- **Compatível com Obsidian Kanban:** reconhece automaticamente checkboxes `- [ ]` / `- [x]`, colunas (`Inbox`, `Backlog`, `Em Andamento`, `Homologação`, `Concluído`) e `#hashtags` existentes sem quebrar o plugin do Obsidian.

---

## Arquitetura & Estrutura de Dados (*Docs-as-a-Database*)

O diagrama abaixo mostra como o RepoLens conecta seu repositório Git, seus agentes de IA e as 5 visualizações sem precisar de banco de dados externo:

```mermaid
flowchart LR
  subgraph GIT["Repositório Git (Fonte Única da Verdade)"]
    MD["docs/ROADMAP*.md<br/>(Frontmatter + Checkboxes + Tags)"]
    SK["skills/repolens/SKILL.md<br/>(Skill Padrão Agnóstica de IA)"]
  end

  subgraph AI["Qualquer Agente de IA"]
    AG["Gemini / Claude / Codex / Cursor<br/>Lê contexto, executa entregas<br/>e registra @agent: e @status:"]
  end

  subgraph LENS["repolens.html (1 Arquivo HTML — Zero Backend)"]
    PR["Parser RoadmapDB<br/>Projeto → @mod → @sub → Fase → Task"]
    V1["Visão Orbital"]
    V2["Gráficos & Analytics"]
    V3["Kanban Bidirecional"]
    V4["Tabela de Pendências"]
    V5["Roadmap por Fases"]
  end

  SK -. orienta .-> AG
  AG <-- "lê e atualiza .md" --> MD
  MD <-- "auto-sync 3s + gravação direta" --> PR
  PR --> V1 & V2 & V3 & V4 & V5
```

### Hierarquia suportada pelo parser

```text
Projeto (frontmatter: project)
 └── Módulo Principal (frontmatter: module  OU  inline: @mod:API)
      └── Submódulo (inline: @sub:vms_recording  OU  #hashtag)
           └── Fase (heading ## Fase 1 — Fundação)
                └── Task (- [ ] / - [x] com @status, @prio, @area, @agent, @due, @blocker)
                     └── Sub-tasks (- [x] / - [ ] calculam % de progresso automaticamente)
```

> **Monorepos & Workspaces (1 arquivo com vários módulos):** use `@mod:` + `@sub:` na mesma task para criar múltiplos módulos principais dentro de um único `ROADMAP.md` ou `ROADMAP-KANBAN.md` (ex.: `@mod:Motor Gráfico` `@sub:nvdec`, `@mod:API` `@sub:vms_recording`).

---

## Tour Visual (5 Visualizações Sincronizadas)

### 1. Visão Geral & Analytics
Sidebar fixa com árvore colapsável de **Módulos & Submódulos**, faixa contínua de métricas, progresso empilhado por fase e distribuição proporcional por status.

![RepoLens — Visão Geral](assets/screenshots/02-overview.png)

### 2. Rastreabilidade por Agente / Modelo de IA (`@agent:`)
Alterne o gráfico entre **Submódulos | Agentes | Áreas** para enxergar imediatamente o volume de entregas concluídas e pendentes por modelo de IA (`Gemini 4 Neon`, `Claude Opus 4.5`, `Claude Sonnet 4.5`, `GPT-5`) e a saúde consolidada de cada módulo.

![RepoLens — Gráfico por Agentes IA](assets/screenshots/03-agents.png)

### 3. Kanban Interativo com Scroll Superior & Criação Direta
6 colunas com **barra de rolagem horizontal alinhada ao topo**, drag-and-drop bidirecional, badges coloridos por família de modelo de IA, barra de progresso das sub-tasks e botão **`+ Adicionar`** em cada coluna (ou atalho de teclado `C`).

![RepoLens — Kanban Interativo](assets/screenshots/04-kanban.png)

### 4. Tabela de Pendências & Roadmap por Fases
- **Pendências:** toggle de 1 clique **`Apenas Pendentes`**, ordenação por qualquer coluna e exportação **CSV / JSON**.
- **Fases:** visão executiva sequencial com objetivo, critério de conclusão e percentual de entrega por etapa.
- **Multi-Projeto & PWA:** gerencie múltiplos repositórios em um único painel, com alternância **Dark / Light Mode**.

---

## Skill Oficial Embarcada (`skills/repolens/SKILL.md`)

O RepoLens já acompanha uma **Skill padrão agnóstica de IA** em [`skills/repolens/SKILL.md`](skills/repolens/SKILL.md) pronta para usar no Antigravity, Claude Code, Codex, Cursor ou qualquer outro agente.

### Como a Skill funciona na prática

1. **Onboarding Inicial (executado 1 única vez ao instalar em um projeto):**
   - Inspeciona a estrutura real do repositório (pastas, crates, pacotes, engines) para mapear os **Módulos (`@mod:`)** e **Submódulos (`@sub:`)** fiéis à arquitetura do projeto.
   - Lê os roadmaps e documentações existentes (`ROADMAP*.md`, `ARCHITECTURE.md`, `ADRs`, `plans/`, `deliveries/`) **sem destruir nem reescrever a documentação técnica**.
   - Cruza com o histórico real do Git (`git log`) para reconciliar o que já está `[x]` concluído versus o que está em andamento, em revisão ou pendente.
   - Padroniza o frontmatter, aplica as tags e gera `docs/roadmap.manifest.json`.
2. **Manutenção Contínua (baixo custo de tokens nas sessões seguintes):**
   - O agente não reescaneia o repositório inteiro: apenas atualiza incrementalmente `- [x]`, `@status:` e assina cada entrega com `` `@agent:<Nome do Modelo>` ``.
3. **Contrato Automático em Todos os Agentes (`AGENTS.md`, `CLAUDE.md`, `.agent/rules/`, etc.):**
   - No onboarding inicial, a skill injeta um contrato curto (~8 linhas) nos arquivos de instrução de agentes do repositório (criando `AGENTS.md` se não existir nenhum). Assim, mesmo com o RepoLens instalado **1 única vez no seu HD (PWA / Multi-Projeto)**, **qualquer agente que abrir aquele projeto no futuro** mantém o roadmap atualizado automaticamente antes de encerrar qualquer entrega.

### Prompt Pronto de 1 Clique (copie e cole em qualquer IA)

```text
Leia skills/repolens/SKILL.md do RepoLens e faça o onboarding inicial deste repositório:
1. Mapeie os módulos reais (@mod:) e submódulos (@sub:) pela estrutura do código;
2. Reconcilie os roadmaps existentes com a documentação e o histórico git log (sem alterar ARCHITECTURE.md, ADRs ou specs);
3. Padronize o frontmatter, tags (@mod:, @sub:, @status:, @prio:, @area:, @agent:) e docs/roadmap.manifest.json;
4. Instale o contrato de governança contínua do RepoLens nos arquivos de instrução de agentes deste projeto (AGENTS.md, CLAUDE.md, .agent/rules/GEMINI.md, .cursor/rules/ ou .github/copilot-instructions.md).
```

---

## Início Rápido em 3 Passos

### 1. Adicione o RepoLens ao seu projeto
```bash
# Recomendado: Git Submodule (atualize depois com: git submodule update --remote tools/repolens)
git submodule add https://github.com/Matheus-Boone/repolens.git tools/repolens

# Ou clone simples
git clone https://github.com/Matheus-Boone/repolens.git tools/repolens
```

### 2. Estruture seu `docs/ROADMAP.md`
```markdown
---
project: Meu Projeto
module: Core App
color: "#6366f1"
---

## Fase 1 — Fundação
**Objetivo:** Colocar a arquitetura base e autenticação em produção.

- [x] **1.1 Setup inicial e Docker** `@sub:Infra & Core` `@prio:alta` `@area:infra` `@agent:Gemini 4 Neon`
- [ ] **1.2 Autenticação RBAC** `@sub:Segurança` `@status:doing` `@prio:critica` `@area:backend` `@agent:Claude Opus 4.5` `@due:2026-12-22`
  > Login, sessões seguras e permissões granulares por perfil.
  - [x] Tela de login e validação de credenciais
  - [ ] Middleware de autorização por rota
```

### 3. Abra no navegador

- **Modo Pasta Local (sem servidor — Chrome/Edge, com gravação direta no `.md`):**
  1. Abra `tools/repolens/repolens.html` direto no navegador.
  2. Clique em **Conectar Pasta `docs/`** e selecione a pasta `docs/` do projeto.
- **Modo Servidor HTTP Local (qualquer navegador):**
  1. Crie `docs/roadmap.manifest.json`:
     ```json
     { "files": ["./ROADMAP.md"] }
     ```
  2. Rode `python -m http.server 8765` (ou `npx serve -l 8765`) na raiz e acesse:
     `http://127.0.0.1:8765/tools/repolens/repolens.html?manifest=../../docs/roadmap.manifest.json`

---

## Referência Rápida de Tags

| Tag | Exemplo | Função |
| :--- | :--- | :--- |
| `@mod:` | `` `@mod:API` `` | Sobrescreve o Módulo Principal (permite múltiplos módulos em 1 arquivo `.md`) |
| `@sub:` | `` `@sub:Segurança` `` | Submódulo / crate / domínio dentro do módulo |
| `@status:` | `` `@status:doing` `` | `backlog` · `todo` · `doing` · `review` · `blocked` · `done` |
| `@prio:` | `` `@prio:critica` `` | `critica` · `alta` · `media` · `baixa` |
| `@area:` | `` `@area:backend` `` | Frente técnica (`backend`, `frontend`, `infra`, `ia`, `dados`, `ux`, etc.) |
| `@agent:` | `` `@agent:Gemini 4 Neon` `` | Modelo de IA ou responsável (colore o badge por família e alimenta o gráfico de Agentes) |
| `@due:` | `` `@due:2026-12-22` `` | Prazo no formato `YYYY-MM-DD` |
| `@blocker:` | `` `@blocker:Aguardando DNS` `` | Destaca o bloqueio em vermelho e envia a task para **Atenção Imediata** |

Especificação completa em [`ROADMAP_SPEC.md`](ROADMAP_SPEC.md).

---

## Atalhos de Teclado

| Tecla | Ação |
| :---: | :--- |
| `C` | Abrir modal **Nova Tarefa** |
| `/` | Focar busca global |
| `Esc` | Fechar modais |

---

## Live Demo & Licença

- **Teste agora no navegador:** https://matheus-boone.github.io/repolens/
- **Licença:** [MIT](LICENSE) © [Matheus Boone](https://github.com/Matheus-Boone)
