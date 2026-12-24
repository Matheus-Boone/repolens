---
name: repolens
description: Inicializa, audita e mantém o RepoLens (Docs-as-a-Database) em qualquer repositório, independente de linguagem ou agente de IA (Antigravity, Claude Code, Codex, Cursor, Windsurf). Executa descoberta inicial de módulos/submódulos (estrutura de código + docs + histórico Git) na primeira instalação e mantém tags `@mod:`, `@sub:`, `@status:`, `@prio:`, `@area:`, `@agent:` e `@tl:` sempre sincronizadas.
---

# RepoLens — Skill Oficial (Agnóstica de IA e Linguagem)

Esta skill ensina **qualquer agente de IA** a configurar e manter o **RepoLens** (`repolens.html`) em qualquer repositório Git, usando os próprios arquivos `ROADMAP*.md` como banco de dados (*Docs-as-a-Database*).

- **Repositório oficial:** `https://github.com/Matheus-Boone/repolens`
- **Live Demo:** `https://matheus-boone.github.io/repolens/`
- **Configuração Global do Agente (Skill Universal):** [`skills/repolens-global/SKILL.md`](../repolens-global/SKILL.md) — use quando quiser configurar qualquer agente de IA globalmente na máquina para chamar esta skill ao final de todo planejamento e de toda entrega.

---

## Fase A — Protocolo de Onboarding Inicial (Executar 1 única vez por projeto)

Quando o usuário pedir para **"inicializar o RepoLens aqui"** (ou adaptar um projeto existente):

### 1. Instalar e abrir o visualizador (Linux / macOS / Windows)
- **Recomendado (Git Submodule):** `git submodule add https://github.com/Matheus-Boone/repolens.git tools/repolens`
- **Ou clone / instalação centralizada:** `git clone https://github.com/Matheus-Boone/repolens.git <pasta-repolens>` (ou copiar `repolens.html` para `tools/repolens/repolens.html`).
- **Como abrir no navegador:**
  - **Servidor local multiplataforma (recomendado — inclui API Git e Multi-Projeto):** `python tools/repolens/serve.py` (ou `python3` no Linux/macOS).
  - **Windows (1 clique em segundo plano):** abrir `tools/repolens/RepoLens.pyw`.
  - **Zero servidor (Chrome/Edge via File System Access API):** abrir `repolens.html` direto no navegador e clicar em **Conectar Pasta `docs/`**.

### 2. Mapear Módulos (`@mod:`) e Submódulos (`@sub:`) reais do projeto
Antes de editar qualquer roadmap, inspecione a arquitetura real do repositório para não inventar categorias genéricas:
- **Monorepos / Workspaces (ex.: Rust `Cargo.toml` com crates, Nx/Turborepo, microserviços):**
  - Agrupe os grandes domínios em **Módulos Principais** (`@mod:`, ex.: `Motor Gráfico`, `API`, `Gestão`, `Gravação`, `Infra`).
  - Mapeie os crates, pacotes ou frentes internas como **Submódulos** (`@sub:`, ex.: `vms_recording`, `rtsp_ingest`, `nvdec`, `e-map`, `ptz`).
- **Apps Monolíticos (Rails, Laravel, Django, Next.js):**
  - Use o app/produto como `module:` no frontmatter (ou divida por grandes módulos via `@mod:`) e cada domínio funcional como `@sub:` (ex.: `Orçamentos`, `Pipelines`, `Segurança`, `Fiscal`, `Campanhas`).

### 3. Reconciliar Documentação Existente + Histórico do Git
- **NUNCA apague nem reescreva** `ARCHITECTURE.md`, `ADRs`, `specs/`, `plans/`, `deliveries/` ou diários históricos.
- Identifique a fonte de tarefas do projeto:
  - Se já existir `docs/ROADMAP-KANBAN.md` (Obsidian Kanban) ou `docs/ROADMAP.md` (com checkboxes `- [ ]` / `- [x]`), trabalhe sobre ele preservando 100% do conteúdo.
  - Se o projeto ainda não tiver roadmap em checkboxes, crie `docs/ROADMAP.md`.
- Rode `git log --oneline -n 60` (e cheque tags/PRs se relevante) para validar:
  - O que já foi entregue em código → marque `- [x]`.
  - O que está em progresso na branch/worktree atual → `` `@status:doing` ``.
  - O que está bloqueado por dependência externa → `` `@status:blocked` `` + `` `@blocker:motivo` ``.
  - O que aguarda homologação/revisão → `` `@status:review` ``.

### 4. Padronizar Frontmatter, Tags e Manifesto
No topo de cada arquivo `ROADMAP*.md` lido pelo RepoLens:
```yaml
---
project: Nome do Projeto
module: Módulo Principal Padrão
color: "#6366f1"
---
```
*(Se o arquivo for Obsidian Kanban, preserve `kanban-plugin: board` no mesmo frontmatter!)*

Em cada task:
```markdown
- [ ] **Título objetivo da entrega** `@mod:API` `@sub:vms_recording` `@status:doing` `@prio:critica` `@area:backend` `@agent:Gemini 4 Neon` `@tl:04` `@due:2026-12-20`
  > Descrição breve ou critério de aceite (opcional).
  - [x] Sub-task concluída
  - [ ] Sub-task pendente
```
> **Dica para 1 arquivo único com vários módulos (ex.: `ROADMAP-KANBAN.md`):** use `@mod:NomeDoModulo` + `@sub:NomeDoSubmodulo` na mesma linha. O RepoLens cria automaticamente a árvore **Módulo → Submódulo** na sidebar com cores distintas, sem precisar quebrar o roadmap em vários arquivos.

#### Timeline Lógica de IA (`@tl:`) no Onboarding
A animação de Timeline (Orbital e Modo Fluxo) **não** depende do histórico Git anterior ao RepoLens. Durante o onboarding:
- Atribua IDs lógicos fictícios `` `@tl:01` ``, `` `@tl:02` ``, ... (ou hierárquicos `` `@tl:1.1` ``, `` `@tl:1.2` ``) a todos os módulos, submódulos e tasks pré-existentes.
- Ordene pela **importância e fluxo arquitetural** (*fundação/infra → core → módulos principais → integrações → backlog*), garantindo uma narrativa visual fluida e coerente sem nenhum nó quebrando a animação.

Crie `docs/roadmap.manifest.json` apontando para os arquivos de tarefas (evitando incluir arquivos puramente narrativos sem checkboxes):
```json
{
  "files": [
    "./ROADMAP.md"
  ]
}
```

### 4.1 Gerar Histórico Git Técnico (Custo Zero de Tokens)
Para popular a aba técnica **Git & Timeline**, o card **Últimos Ajustes** e diffs pós-onboarding **sem gastar tokens lendo o repositório inteiro**, execute o extrator determinístico:
```bash
python tools/repolens/history.py . --since-roadmap
```
*(Ou `python <caminho-do-repolens>/history.py . --since-roadmap` quando usar uma instalação centralizada; sem `--since-roadmap`, commits anteriores ao primeiro `ROADMAP*.md` permanecem marcados com `"preRoadmap": true`.)* Isso gera `roadmap.history.json` na mesma pasta dos `ROADMAP*.md` em ~1 segundo. A animação da Visão Orbital/Fluxo usa exclusivamente `@tl:`.

### 5. Instalar o Contrato de Manutenção Contínua (Obrigatório — Agnóstico de Agente)
Para garantir que **qualquer agente de IA futuro** (Gemini, Claude Code, Codex, Cursor, Copilot) mantenha o roadmap sempre sincronizado com a realidade do código sem o usuário precisar lembrar:
- Detecte quais arquivos de instrução de agentes existem na raiz/configuração do projeto (`AGENTS.md`, `CLAUDE.md`, `.agent/rules/GEMINI.md`, `.cursor/rules/`, `.github/copilot-instructions.md`).
- Se nenhum existir, crie `AGENTS.md` na raiz do repositório.
- Adicione (sem sobrescrever regras existentes) o bloco abaixo:

```markdown
## Governança do Roadmap (RepoLens)
- Fonte única da verdade: `docs/ROADMAP.md` (ou `docs/ROADMAP-KANBAN.md`).
- **Acionamento Obrigatório da Skill `repolens`:** chame a skill `repolens` ao final de **todo planejamento** e ao final de **toda entrega** para manter o RepoLens e a documentação do projeto sempre atualizados.
- **Antes de iniciar** uma entrega relevante: marque `` `@status:doing` `` e assine `` `@agent:<Seu Modelo>` ``.
- **Ao final de todo planejamento:** registre/atualize no roadmap as novas fases, `@mod:`, `@sub:`, tasks, sub-tasks, `@prio:`, `@area:`, `@agent:` e incremente `` `@tl:` `` sequencialmente, mantendo os documentos de plano sincronizados (sem sobrescrever ADRs ou históricos).
- **Ao final de toda entrega** (antes do commit/encerramento): marque `- [x]`, atualize as sub-tasks, mantenha `` `@agent:<Seu Modelo>` ``, registre eventuais follow-ups com `` `@tl:` `` incrementado e atualize a documentação do projeto impactada (`README.md`, `CHANGELOG.md`, `docs/`).
- **Ao encontrar bloqueio:** marque `` `@status:blocked` `` + `` `@blocker:<motivo>` ``.
- **Proteção da branch principal (`main`/`master`):** nunca executar `git push --force` (`-f`), `git reset --hard` sobre commits já enviados ou exclusão da branch principal; em repositórios públicos ou GitHub Pro, ativar o Ruleset `Protect default branch` bloqueando `deletion` e `non_fast_forward`.
- **Definição de pronto:** nenhum planejamento e nenhuma entrega relevante estão concluídos enquanto o roadmap e a documentação correspondente não refletirem o estado real do código.
```

---

## Fase B — Manutenção Contínua (Baixo custo de tokens — todas as sessões futuras)

Depois do onboarding inicial, **não reescaneie o repositório inteiro** — invoque esta skill de forma incremental em três momentos-chave:
1. **Ao iniciar uma task relevante:** atualize para `` `@status:doing` `` e assine `` `@agent:<Nome Legível do Modelo>` `` (ex.: `Gemini 4 Neon`, `Claude Opus 4.5`, `Claude Sonnet 4.5`, `GPT-5`).
2. **Ao final de todo planejamento (arquitetura, spec, sprint ou plano técnico):** adicione/refine as fases, módulos (`@mod:`), submódulos (`@sub:`), tasks (`- [ ]`) e sub-tasks planejadas com `@prio:`, `@area:`, `@agent:` e `` `@tl:` `` incrementado a partir do maior ID existente (ex.: `@tl:12` ou `@tl:2.3`), sincronizando a documentação de planejamento sem destruir ADRs ou históricos.
3. **Ao final de toda entrega (feature, bugfix, refatoração, release ou PR):** marque `- [x]` nas tasks e sub-tasks concluídas, atualize `@status:` (`done`, `review`, ou `blocked` + `` `@blocker:Descrição curta` ``), mantenha `` `@agent:<Nome Legível do Modelo>` ``, registre eventuais pendências descobertas com `@tl:` incrementado, atualize `roadmap.history.json` (`history.py . --since-roadmap`) quando disponível e atualize a documentação do projeto impactada pela entrega (`README.md`, `CHANGELOG.md`, guias em `docs/`).

### Referência Rápida de Tags
| Tag | Valores |
| :--- | :--- |
| `@mod:` / `@module:` | Módulo Principal (sobrescreve `module:` do frontmatter) |
| `@sub:` / `@submodule:` | Submódulo / crate / domínio dentro do Módulo Principal |
| `@tl:` | Ordem na Timeline Lógica de IA (`01`, `02`, `1.1`, `1.2`) |
| `@status:` | `backlog` \| `todo` \| `doing` \| `review` \| `blocked` \| `done` |
| `@prio:` | `critica` \| `alta` \| `media` \| `baixa` |
| `@area:` | `backend` \| `frontend` \| `infra` \| `ia` \| `dados` \| `ux` \| `mobile` \| `qa` |
| `@agent:` / `@owner:` | Nome legível do modelo de IA ou pessoa responsável |
| `@due:` | Data ISO `YYYY-MM-DD` |
| `@blocker:` | Motivo curto do bloqueio |
| `@est:` | Estimativa livre (ex.: `4h`, `2d`) |

---

## Fase C — Protocolo e Prompt de Atualização (Projetos que já usam RepoLens)

Quando o usuário pedir para **"atualizar o RepoLens"** em um projeto que já possui `docs/ROADMAP*.md`:
1. **Atualizar o visualizador:**
   - Se instalado como submodule: `git submodule update --remote tools/repolens`
   - Se instalado de forma centralizada: `git -C <pasta-repolens> pull`
   - Se copiado avulso: substituir `repolens.html` pela versão mais recente.
2. **Backfill de `@tl:` preservando 100% do conteúdo:**
   - Leia todos os `ROADMAP*.md` sem apagar nem reordenar tasks ou históricos existentes.
   - Adicione IDs lógicos `@tl:01`, `@tl:02`, ... (ou hierárquicos `@tl:1.1`, `@tl:1.2`) nas tasks que ainda não possuem `@tl:`, seguindo a importância/fluxo arquitetural (*fundação → core → módulos principais → integrações → backlog*).
3. **Atualizar o Contrato de Governança:**
   - Revise `AGENTS.md`, `CLAUDE.md`, `.agent/rules/GEMINI.md`, `.cursor/rules/` ou `.github/copilot-instructions.md` garantindo que a regra de incremento de `@tl:` ao criar novas tasks/submódulos esteja presente.
4. **Atualizar histórico técnico (opcional):**
   - Execute `python tools/repolens/history.py . --since-roadmap` (ou via `<pasta-repolens>/history.py`).

### Prompt de Atualização de 1 Clique (`v1.4.1`)
```text
Atualize o RepoLens para a v1.4.1 neste repositório seguindo a Fase C de skills/repolens/SKILL.md (passos obrigatórios):
1. Atualize o visualizador (`git submodule update --remote tools/repolens`, ou atualize/substitua `repolens.html` pela versão mais recente);
2. Revise o roadmap existente (`ROADMAP*.md`) — ou crie `docs/ROADMAP.md` se não existir — reconciliando com o estado real do repositório, preservando 100% das tasks, sub-tasks e notas e conferindo frontmatter + tags (`@mod:`, `@sub:`, `@status:`, `@prio:`, `@area:`, `@agent:`);
3. Crie e aplique o novo padrão de Timeline Lógica de IA (`@tl:`) em TODOS os módulos, submódulos e tasks (atribuindo IDs lógicos fictícios `@tl:01`, `@tl:02`, ... ou `@tl:1.1`, `@tl:1.2` em ordem arquitetural: fundação -> core -> módulos principais -> integrações -> backlog, sem depender do histórico Git pré-RepoLens e garantindo que nenhum nó fique sem `@tl:`);
4. Atualize o bloco de governança contínua (`## Governança do Roadmap (RepoLens)`) em `AGENTS.md`, `CLAUDE.md`, `.agent/rules/GEMINI.md`, `.cursor/rules/` ou `.github/copilot-instructions.md` (criando `AGENTS.md` se nenhum existir), reforçando a obrigação de seguir e incrementar `@tl:`;
5. Opcionalmente, execute `python tools/repolens/history.py . --since-roadmap` (ou via `<pasta-repolens>/history.py`) para alinhar `roadmap.history.json` ao novo padrão.
```
