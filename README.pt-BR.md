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
    PR["Parser RoadmapDB<br/>Projeto → @mod → @sub → Fase → Task (@tl)"]
    V1["Visão Orbital & Fluxo"]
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
                └── Task (- [ ] / - [x] com @tl, @status, @prio, @area, @agent, @due, @blocker)
                     └── Sub-tasks (- [x] / - [ ] calculam % de progresso automaticamente)
```

> **Monorepos & Workspaces (1 arquivo com vários módulos):** use `@mod:` + `@sub:` na mesma task para criar múltiplos módulos principais dentro de um único `ROADMAP.md` ou `ROADMAP-KANBAN.md` (ex.: `@mod:Motor Gráfico` `@sub:nvdec`, `@mod:API` `@sub:vms_recording`).

---

## Tour Visual (Dual Dashboard & Visualizações Sincronizadas)

### 0. Dual Dashboard (`Orbital` + `Fluxo`), Expansão Big Bang & Timeline Lógica (`@tl:`)
- **Constelação Orbital Radial:** expansão física real estilo **Big Bang** a partir do núcleo na 1ª carga, no botão **`Replay`** e nos passos da Timeline, com **zoom suave de câmera** (`animateViewTo`) e **Ambient Living System** (loops sutis que pausam automaticamente em aba inativa, com toggle `Animação em loop` em `Grafo` e suporte a `prefers-reduced-motion`).
- **Cena de Sistema Solar:** o projeto é o sol, os módulos são planetas iluminados por ele e os submódulos são luas em anéis regulares, sobre um céu estrelado com paralaxe. Os módulos ocupam órbitas elípticas (menores perto do sol). O tamanho segue o número de tasks, os nomes ficam dentro dos círculos e módulos com mais de 15 submódulos reúnem os concluídos em um nó clicável `+N`.
- **Árvore de Fluxo Horizontal (`[Orbital | Fluxo]`):** palco cinematográfico centralizado em 3 colunas (**Módulos | Submódulos | Fases | Status**, padrão **Módulos** no nível Projeto) com **Orbe 4 camadas** e espectrograma radial de 80 raios, contraste de palco com feixe duplo e flare radiante em 3 camadas, e **Arco Semi-Circular profundo** com nós em anel duplo, micro-medidor de 3 pontos e paginação suave.
- **Efeito Apple Dock Magnification (Wave Hover):** onda fluida de aproximação (curva gaussiana GPU-only, 60fps, respeitando `prefers-reduced-motion`) no Arco e Cards do Modo Fluxo, Dock de KPIs, Toolbar, Régua Vertical da Timeline, Sidebar, Drawer `#selection` (incluindo as 15 barras degradê), `Atenção Imediata`, `Últimos Ajustes`, Kanban e Tabela.
- **Timeline Lógica de IA (`@tl:`):** régua vertical ancorada na lateral esquerda (velocidade padrão `2×`, `1×`/`2×`/`4×`, Play/Pause, scrubber) orientada por IDs lógicos `@tl:01`, `@tl:02`, `@tl:1.1` (com fallback determinístico `tl-auto-01`) — 100% desacoplada do histórico Git anterior ao RepoLens.
- **Dock Flutuante de KPIs + Atenção Imediata & Drawer `#selection`:** dock com contadores `tabular-nums` ao vivo, painel expansível de bloqueios/críticas e drawer direito em vidro hairline com **gráfico de no máximo 15 barras em degradê**, grid `2×2` de KPIs e ações rápidas **Ver em Fluxo / Kanban**.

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
- **Multi-Projeto, Temas & PWA:** gerencie múltiplos repositórios em um único painel, com temas **Dark / Light / Catppuccin Mocha** e **Theme Studio** personalizado.

---

## Skills Oficiais Embarcadas (`skills/repolens/` & `skills/repolens-global/`)

O RepoLens acompanha duas **Skills oficiais agnósticas de IA** prontas para usar no Antigravity, Claude Code, Codex, Cursor, Windsurf ou qualquer outro agente:

- **[`skills/repolens-global/SKILL.md`](skills/repolens-global/SKILL.md) (Skill Universal de Configuração Global):** ensina e entrega o **Prompt Universal** para configurar qualquer agente **de modo global na máquina** — criando a skill global `repolens` e a regra permanente que obriga o agente a chamá-la ao final de **todo planejamento** e ao final de **toda entrega**, mantendo o RepoLens e a documentação sempre atualizados.
- **[`skills/repolens/SKILL.md`](skills/repolens/SKILL.md) (Skill Operacional de Repositório):** protocolo completo de onboarding inicial, manutenção contínua com baixo custo de tokens e atualização de projetos existentes.

### Como funciona na prática

1. **Configuração Global do Agente (executada 1 única vez na máquina):**
   - Cria a skill global `repolens` no diretório global de skills do seu agente (Antigravity, Claude Code, Codex, Cursor, Windsurf, Copilot, etc.) e adiciona a regra global permanente (sem sobrescrever regras existentes).
   - Garante que **todo planejamento** e **toda entrega** em qualquer projeto com RepoLens invoquem automaticamente a skill `repolens` para manter roadmaps (`@tl:`, `@status:`, `@agent:`) e documentação sempre sincronizados.
2. **Onboarding Inicial (executado 1 única vez ao instalar em um projeto):**
   - Inspeciona a estrutura real do repositório (pastas, crates, pacotes, engines) para mapear os **Módulos (`@mod:`)** e **Submódulos (`@sub:`)** fiéis à arquitetura do projeto.
   - Lê os roadmaps e documentações existentes (`ROADMAP*.md`, `ARCHITECTURE.md`, `ADRs`, `plans/`, `deliveries/`) **sem destruir nem reescrever a documentação técnica**.
   - Cruza com o histórico real do Git (`git log`) para reconciliar o que já está `[x]` concluído versus o que está em andamento, em revisão ou pendente.
   - Atribui IDs lógicos de Timeline (`@tl:01`..`@tl:NN` ou `@tl:1.1`, `@tl:1.2`) por importância arquitetural (*fundação → core → módulos principais → integrações → backlog*) para a animação Orbital/Fluxo funcionar sem depender de commits pré-RepoLens.
   - Padroniza o frontmatter, aplica as tags e gera `docs/roadmap.manifest.json`.
3. **Manutenção Contínua & Contrato Automático (`AGENTS.md`, `CLAUDE.md`, `.agent/rules/`, etc.):**
   - O agente nunca reescaneia o repositório inteiro nas sessões seguintes: apenas atualiza incrementalmente `- [x]`, `@status:`, `@agent:`, incrementa `@tl:` e sincroniza a documentação afetada ao final de cada planejamento e entrega.

### Prompt Universal — Configuração Global do Agente (1 única vez por máquina/agente)

> Recomendado para **todo mundo que já usa o RepoLens ou vai instalar o RepoLens**. Cole este prompt no seu agente de IA para criar a skill global `repolens` e configurar o acionamento automático ao final de todo planejamento e de toda entrega (especificação completa em [`skills/repolens-global/SKILL.md`](skills/repolens-global/SKILL.md)):

```text
Configure meu ambiente de IA de modo GLOBAL nesta máquina para trabalhar sempre com o RepoLens (Docs-as-a-Database — https://github.com/Matheus-Boone/repolens), seguindo obrigatoriamente estas etapas sem apagar nem sobrescrever minhas regras ou skills existentes:

1. IDENTIFICAR O AMBIENTE GLOBAL DO AGENTE:
   - Detecte automaticamente qual agente/IDE você é (Antigravity/Gemini, Claude Code, OpenAI Codex, Cursor, Windsurf, GitHub Copilot, Cline/Roo Code ou similar) e localize o diretório GLOBAL de skills e o arquivo GLOBAL de regras permanentes da máquina.

2. CRIAR A SKILL GLOBAL `repolens` (`<dir-global-skills>/repolens/SKILL.md`):
   - Crie (ou atualize de forma idempotente) a skill global `repolens` com o protocolo completo de manutenção do RepoLens e da documentação:
     - Detectar repositórios com RepoLens (`docs/ROADMAP*.md`, `ROADMAP*.md`, `docs/roadmap.manifest.json`, `tools/repolens`) e suportar onboarding completo quando solicitado;
     - Seguir o padrão Docs-as-a-Database: frontmatter YAML (`project`, `module`, `color`, preservando `kanban-plugin: board`), checkboxes `- [ ]` / `- [x]`, sub-tasks e tags inline (`@mod:`, `@sub:`, `@tl:`, `@status:`, `@prio:`, `@area:`, `@agent:<Nome Legível do Modelo>`, `@due:`, `@blocker:`, `@est:`);
     - Aplicar e incrementar sequencialmente a Timeline Lógica (`@tl:`) em novas tasks/submódulos (ordem arquitetural no onboarding: fundação -> core -> módulos principais -> integrações -> backlog);
     - Ao final de TODO PLANEJAMENTO: registrar/atualizar fases, `@mod:`, `@sub:`, tasks, sub-tasks, `@prio:`, `@area:`, `@agent:` e `@tl:` sequencial no `ROADMAP*.md` e sincronizar a documentação de planejamento sem destruir ADRs ou históricos;
     - Ao final de TODA ENTREGA: marcar `- [x]` em tasks e sub-tasks, atualizar `@status:` / `@blocker:`, assinar `@agent:<Nome Legível do Modelo>`, registrar follow-ups com `@tl:` incrementado, atualizar `roadmap.manifest.json`/`roadmap.history.json` (`history.py . --since-roadmap`) quando aplicável e atualizar a documentação do projeto impactada (`README.md`, `CHANGELOG.md`, `docs/`) preservando ADRs e históricos;
     - Operar de forma incremental após o onboarding (baixo custo de tokens) e nunca executar `git push --force` ou `git reset --hard` destrutivo em `main`/`master`.

3. REGISTRAR A REGRA GLOBAL PERMANENTE (AUTO-ACIONAMENTO DA SKILL):
   - Anexe (sem sobrescrever regras existentes) a seção `## Governança Global — RepoLens & Documentação` no arquivo global de regras do agente, exigindo invocar/executar a skill global `repolens`:
     1. Ao iniciar uma tarefa relevante (`@status:doing` + `@agent:<Seu Modelo>`);
     2. Ao final de TODO planejamento (arquitetura, spec, sprint ou plano técnico);
     3. Ao final de TODA entrega (feature, bugfix, refatoração, release ou PR).
   - Defina como DoD Global que nenhum planejamento e nenhuma entrega estão concluídos enquanto o RepoLens (`ROADMAP*.md`) e a documentação correspondente não refletirem fielmente o estado real do repositório.

4. VALIDAÇÃO FINAL:
   - Confirme que a skill global e a regra global foram salvas corretamente sem remover configurações anteriores e informe exatamente os caminhos criados/atualizados.
```

### Prompt Pronto de 1 Clique — Instalação / Onboarding (qualquer projeto)

```text
Instale e configure o RepoLens neste repositório seguindo skills/repolens/SKILL.md:
1. Se o RepoLens ainda não estiver instalado, adicione-o como Git Submodule em tools/repolens (git submodule add https://github.com/Matheus-Boone/repolens.git tools/repolens) ou utilize a instalação central existente;
2. Inspecione a estrutura real do código (pastas, workspaces, crates, pacotes, serviços) para mapear os Módulos Principais (@mod:) e Submódulos (@sub:) reais;
3. Reconcilie roadmaps existentes com a documentação do projeto e o histórico recente do git log sem alterar ARCHITECTURE.md, ADRs ou specs (crie docs/ROADMAP.md se não existir);
4. Padronize frontmatter YAML, tags inline (@mod:, @sub:, @status:, @prio:, @area:, @agent:) e atribua IDs lógicos de Timeline (@tl:01, @tl:02, ... ou @tl:1.1, @tl:1.2) em ordem arquitetural (fundação -> core -> módulos principais -> integrações -> backlog), sem depender de commits pré-RepoLens;
5. Crie docs/roadmap.manifest.json e, opcionalmente, gere roadmap.history.json via `python tools/repolens/history.py . --since-roadmap`;
6. Instale o bloco de governança contínua do RepoLens (incluindo @status:, @agent: e incremento de @tl:) nos arquivos de instrução de agentes deste projeto (AGENTS.md, CLAUDE.md, .agent/rules/GEMINI.md, .cursor/rules/ ou .github/copilot-instructions.md; crie AGENTS.md se nenhum existir).
```

### Prompt Pronto de 1 Clique — Atualização (projetos que já têm RepoLens)

```text
Atualize o RepoLens para a v1.4.1 neste repositório seguindo skills/repolens/SKILL.md (passos obrigatórios):
1. Atualize o visualizador do RepoLens (`git submodule update --remote tools/repolens`, ou atualize/copie o novo `repolens.html` caso use instalação central/avulsa);
2. Revise o roadmap existente (`ROADMAP*.md`) — ou crie `docs/ROADMAP.md` se não existir — reconciliando com o estado real do repositório, preservando 100% das tasks, sub-tasks e notas e conferindo o frontmatter YAML + tags (`@mod:`, `@sub:`, `@status:`, `@prio:`, `@area:`, `@agent:`);
3. Crie e aplique o novo padrão de Timeline Lógica de IA (`@tl:`) em TODOS os módulos, submódulos e tasks, atribuindo IDs lógicos fictícios (`@tl:01`, `@tl:02`, ... ou hierárquicos `@tl:1.1`, `@tl:1.2`) em ordem arquitetural (fundação -> core -> módulos principais -> integrações -> backlog), sem depender do histórico Git pré-RepoLens na animação Orbital/Fluxo e garantindo que nenhum nó fique sem `@tl:`;
4. Atualize o bloco de governança contínua (`## Governança do Roadmap (RepoLens)`) em `AGENTS.md`, `CLAUDE.md`, `.agent/rules/GEMINI.md`, `.cursor/rules/` ou `.github/copilot-instructions.md` (criando `AGENTS.md` se nenhum existir), reforçando a obrigação de seguir e incrementar `@tl:` em todas as novas entregas;
5. Opcionalmente, execute `python tools/repolens/history.py . --since-roadmap` para alinhar `roadmap.history.json` ao novo padrão.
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

- [x] **1.1 Setup inicial e Docker** `@sub:Infra & Core` `@prio:alta` `@area:infra` `@agent:Gemini 4 Neon` `@tl:01`
- [ ] **1.2 Autenticação RBAC** `@sub:Segurança` `@status:doing` `@prio:critica` `@area:backend` `@agent:Claude Opus 4.5` `@tl:02` `@due:2026-12-22`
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
| `@tl:` | `` `@tl:01` `` · `` `@tl:1.2` `` | Ordem na Timeline Lógica de IA para animações Orbital e Fluxo (ordenação natural, fallback automático `tl-auto-01` quando omitida) |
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
