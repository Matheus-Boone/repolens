---
name: repolens-global
description: Skill universal para configurar qualquer agente de IA (Antigravity, Claude Code, OpenAI Codex, Cursor, Windsurf, GitHub Copilot, Cline, etc.) de modo GLOBAL na máquina do usuário para usar o RepoLens. Ensina e entrega o Prompt Universal que instrui o agente a criar a skill global `repolens` e registrar a regra global obrigatória para invocar essa skill ao final de todo planejamento e ao final de toda entrega, mantendo o RepoLens (`ROADMAP*.md`, `@tl:`, `@agent:`) e a documentação do projeto sempre atualizados.
---

# RepoLens — Skill Universal de Configuração Global do Agente

Esta skill ensina **qualquer pessoa** (que já utiliza ou vai instalar o **RepoLens**) e **qualquer agente de IA** a configurar o ambiente **de modo global na máquina**, garantindo que o agente:

1. **Crie/instale a skill global `repolens`** no diretório global de skills do agente utilizado;
2. **Configure uma regra global permanente** (sem sobrescrever regras existentes do usuário) obrigando o agente a **invocar a skill `repolens` ao final de todo planejamento e ao final de toda entrega** em qualquer repositório que utilize RepoLens;
3. **Mantenha sincronizados tanto o RepoLens** (`ROADMAP*.md`, tags `@mod:`, `@sub:`, `@tl:`, `@status:`, `@prio:`, `@area:`, `@agent:`, sub-tasks, manifesto e histórico) **quanto a documentação do projeto** (sem destruir ADRs, especificações ou registros históricos).

- **Repositório oficial:** `https://github.com/Matheus-Boone/repolens`
- **Skill operacional de projeto:** [`skills/repolens/SKILL.md`](../repolens/SKILL.md)
- **Especificação do formato:** [`ROADMAP_SPEC.md`](../../ROADMAP_SPEC.md)

---

## 1. Prompt Universal de Configuração Global (Copie e Cole em Qualquer Agente)

Use este prompt **1 única vez por agente de IA** na sua máquina (funciona tanto para quem **já usa o RepoLens** quanto para quem **ainda vai instalar**).

### Versão em Português (PT-BR)

```text
Configure meu ambiente de IA de modo GLOBAL nesta máquina para trabalhar sempre com o RepoLens (Docs-as-a-Database — https://github.com/Matheus-Boone/repolens), seguindo obrigatoriamente estas etapas sem apagar nem sobrescrever minhas regras ou skills existentes:

1. IDENTIFICAR O AMBIENTE GLOBAL DO AGENTE:
   - Detecte automaticamente qual agente/IDE você é (Antigravity/Gemini, Claude Code, OpenAI Codex, Cursor, Windsurf, GitHub Copilot, Cline/Roo Code ou similar) e localize:
     a) O diretório GLOBAL de skills da máquina;
     b) O arquivo GLOBAL de regras/instruções permanentes da máquina.

2. CRIAR A SKILL GLOBAL `repolens` (`<dir-global-skills>/repolens/SKILL.md`):
   - Crie (ou atualize de forma idempotente) a skill global `repolens` contendo o protocolo completo e enxuto para manter o RepoLens e a documentação de qualquer projeto sempre atualizados:
     - **Detecção automática:** reconhecer projetos com RepoLens pela presença de `docs/ROADMAP*.md`, `ROADMAP*.md`, `docs/roadmap.manifest.json` ou `tools/repolens` (e realizar o onboarding completo quando o usuário pedir para instalar o RepoLens em um projeto novo ou existente).
     - **Padrão obrigatório do Markdown (Docs-as-a-Database):** frontmatter YAML (`project`, `module`, `color`, preservando `kanban-plugin: board` se for Obsidian Kanban) + checkboxes `- [ ]` / `- [x]` + sub-tasks indentadas + tags inline entre crases: `@mod:`, `@sub:`, `@tl:`, `@status:` (`backlog|todo|doing|review|blocked|done`), `@prio:` (`critica|alta|media|baixa`), `@area:`, `@agent:<Nome Legível do Modelo>`, `@due:YYYY-MM-DD`, `@blocker:<motivo>` e `@est:`.
     - **Timeline Lógica (`@tl:`):** no onboarding, atribuir IDs lógicos (`@tl:01`, `@tl:02` ou `@tl:1.1`, `@tl:1.2`) em ordem arquitetural (fundação -> core -> módulos principais -> integrações -> backlog), sem depender de commits Git pré-RepoLens; em manutenções futuras, sempre incrementar `@tl:` a partir do maior ID existente ao criar novas tasks ou submódulos.
     - **Protocolo ao final de TODO PLANEJAMENTO:** registrar/atualizar no `ROADMAP*.md` as fases, módulos (`@mod:`), submódulos (`@sub:`), tasks e sub-tasks planejadas com `@prio:`, `@area:`, `@agent:` e `@tl:` sequencial; sincronizar a documentação de planejamento do projeto (`docs/`, `plans/`, specs) sem apagar históricos ou ADRs.
     - **Protocolo ao final de TODA ENTREGA:** marcar `- [x]` nas tasks e sub-tasks entregues, atualizar `@status:` (`done`, `review` ou `blocked` + `@blocker:`), assinar `@agent:<Nome Legível do Modelo>`, registrar eventuais pendências/dívidas técnicas descobertas com `@tl:` incrementado, atualizar `roadmap.manifest.json` se novos roadmaps forem criados, atualizar `roadmap.history.json` via `history.py . --since-roadmap` quando disponível, e atualizar a documentação técnica/funcional afetada pela entrega (`README.md`, `CHANGELOG.md`, guias em `docs/`), preservando intactos `ARCHITECTURE.md` (exceto adições reais), `ADRs` e históricos.
     - **Protocolo ao iniciar tarefa relevante:** marcar `@status:doing` e assinar `@agent:<Nome Legível do Modelo>`.
     - **Eficiência e segurança:** após o onboarding inicial, operar apenas de forma incremental (baixo custo de tokens, sem reescanear o repositório inteiro); nunca executar `git push --force` ou `git reset --hard` destrutivo em `main`/`master`.

3. REGISTRAR A REGRA GLOBAL PERMANENTE (AUTO-ACIONAMENTO DA SKILL):
   - No arquivo global de regras do agente, adicione (anexando sem sobrescrever nada existente) uma seção `## Governança Global — RepoLens & Documentação` com as seguintes ordens obrigatórias:
     - Sempre que estiver atuando em um repositório que utiliza RepoLens (ou ao instalar o RepoLens), **invoque/execute obrigatoriamente a skill global `repolens`**:
       1. **Ao final de todo planejamento** (arquitetura, spec, sprint, plano técnico ou quebra de tarefas);
       2. **Ao final de toda entrega** (feature, bugfix, refatoração, release, PR ou encerramento de tarefa);
       3. **Ao iniciar uma tarefa relevante** (atualizando `@status:doing` e `@agent:<Seu Modelo>`).
     - **Definição de Pronto (DoD Global):** nenhum planejamento e nenhuma entrega podem ser considerados concluídos enquanto o RepoLens (`ROADMAP*.md`) e a documentação correspondente do projeto não refletirem fielmente o estado real do repositório.
     - **Se o repositório ainda não tiver governança local:** sugerir ou injetar o bloco `## Governança do Roadmap (RepoLens)` em `AGENTS.md` (ou `CLAUDE.md`/regras locais) quando estiver instalando/atualizando o RepoLens naquele projeto.

4. VALIDAÇÃO FINAL:
   - Verifique que o arquivo da skill global e o arquivo de regras globais foram gravados corretamente, sem remover configurações anteriores, e me informe exatamente os caminhos criados/atualizados e como a skill será acionada automaticamente.
```

### English Version (EN)

```text
Configure my AI environment GLOBALLY on this machine to always work with RepoLens (Docs-as-a-Database — https://github.com/Matheus-Boone/repolens), following these mandatory steps without deleting or overwriting any of my existing rules or skills:

1. DETECT THE AGENT'S GLOBAL ENVIRONMENT:
   - Automatically detect which AI agent/IDE you are (Antigravity/Gemini, Claude Code, OpenAI Codex, Cursor, Windsurf, GitHub Copilot, Cline/Roo Code, or similar) and locate:
     a) The machine's GLOBAL skills directory;
     b) The machine's GLOBAL permanent rules/instructions file.

2. CREATE THE GLOBAL `repolens` SKILL (`<global-skills-dir>/repolens/SKILL.md`):
   - Create (or idempotently update) the global `repolens` skill containing the complete, token-efficient protocol to keep RepoLens and project documentation permanently synchronized:
     - **Auto-detection:** recognize RepoLens repositories via `docs/ROADMAP*.md`, `ROADMAP*.md`, `docs/roadmap.manifest.json`, or `tools/repolens` (and run full initial onboarding when asked to install RepoLens in a new or existing repo).
     - **Mandatory Markdown standard (Docs-as-a-Database):** YAML frontmatter (`project`, `module`, `color`, preserving `kanban-plugin: board` for Obsidian Kanban) + `- [ ]` / `- [x]` checkboxes + indented sub-tasks + backticked inline tags: `@mod:`, `@sub:`, `@tl:`, `@status:` (`backlog|todo|doing|review|blocked|done`), `@prio:` (`critical|high|medium|low`), `@area:`, `@agent:<Readable Model Name>`, `@due:YYYY-MM-DD`, `@blocker:<reason>`, and `@est:`.
     - **Logical AI Timeline (`@tl:`):** during onboarding, assign logical IDs (`@tl:01`, `@tl:02` or `@tl:1.1`, `@tl:1.2`) ordered by architectural flow (foundation -> core -> key modules -> integrations -> backlog), independent of pre-RepoLens Git history; during ongoing work, always increment `@tl:` from the highest existing ID when creating new tasks or submodules.
     - **End-of-Planning Protocol (mandatory after EVERY plan):** add/update planned phases, modules (`@mod:`), submodules (`@sub:`), tasks, and sub-tasks in `ROADMAP*.md` with `@prio:`, `@area:`, `@agent:`, and sequential `@tl:` IDs; sync relevant planning docs (`docs/`, `plans/`, specs) without overwriting ADRs or history.
     - **End-of-Delivery Protocol (mandatory after EVERY delivery):** check off `- [x]` for completed tasks and sub-tasks, update `@status:` (`done`, `review`, or `blocked` + `@blocker:`), sign with `@agent:<Readable Model Name>`, log newly discovered follow-ups with incremented `@tl:`, update `roadmap.manifest.json` if new roadmaps are added, refresh `roadmap.history.json` via `history.py . --since-roadmap` when available, and update affected project docs (`README.md`, `CHANGELOG.md`, relevant `docs/`) without destroying ADRs or historical logs.
     - **Task Start Protocol:** mark `@status:doing` and sign `@agent:<Readable Model Name>` when starting significant work.
     - **Efficiency & Safety:** after initial onboarding, apply strictly incremental updates (low token cost, never rescan the whole repo); never run destructive `git push --force` or `git reset --hard` on `main`/`master`.

3. REGISTER THE GLOBAL PERMANENT RULE (AUTO-INVOCATION):
   - In the agent's global rules file, append (without overwriting existing instructions) a `## Global Governance — RepoLens & Documentation` section enforcing:
     - Whenever working in a repository that uses RepoLens (or while installing RepoLens), **always invoke/execute the global `repolens` skill**:
       1. **At the end of every planning phase** (architecture, spec, sprint, implementation plan, or task breakdown);
       2. **At the end of every delivery** (feature, bugfix, refactor, release, PR, or task completion);
       3. **When starting any significant task** (setting `@status:doing` and `@agent:<Your Model>`).
     - **Global Definition of Done (DoD):** no planning phase and no delivery is complete until RepoLens (`ROADMAP*.md`) and the corresponding project documentation accurately reflect the real state of the repository.

4. FINAL VERIFICATION:
   - Confirm that both the global skill file and global rules file were written cleanly without removing any prior user configuration, and report the exact file paths created/updated.
```

---

## 2. Mapa de Diretórios Globais por Agente de IA

Quando um agente executar o Prompt Universal acima, ele deve usar os caminhos nativos do próprio ambiente (criando diretórios pai se ainda não existirem):

| Agente / IDE | Diretório Global de Skills | Arquivo Global de Regras Permanentes |
| :--- | :--- | :--- |
| **Antigravity (Gemini)** | `~/.gemini/config/skills/repolens/SKILL.md` | `~/.gemini/GEMINI.md` ou `~/.gemini/config/rules/repolens-global.md` |
| **Claude Code** | `~/.claude/skills/repolens/SKILL.md` | `~/.claude/CLAUDE.md` |
| **OpenAI Codex CLI** | `~/.codex/skills/repolens/SKILL.md` *(ou `~/.agents/skills/repolens/SKILL.md`)* | `~/.codex/AGENTS.md` |
| **Cursor** | `~/.cursor/skills/repolens/SKILL.md` | **User Rules** *(Settings → Rules)* ou `~/.cursor/rules/repolens-global.mdc` |
| **Windsurf** | `~/.codeium/windsurf/skills/repolens/SKILL.md` | `~/.codeium/windsurf/memories/global_rules.md` |
| **GitHub Copilot** | Perfil de usuário `prompts/` / `.github/skills/repolens/SKILL.md` | Instruções globais do usuário (`*.instructions.md`) + `.github/copilot-instructions.md` por repo |
| **Cline / Roo Code / OpenCode / Outros** | Diretório global de skills do agente (fallback: `.agents/skills/repolens/SKILL.md` no projeto) | Arquivo global de custom instructions do agente (fallback: `AGENTS.md` no projeto) |

> **Regra de Ouro:** **NUNCA sobrescreva** arquivos globais existentes do usuário (`GEMINI.md`, `CLAUDE.md`, `AGENTS.md`, `global_rules.md`). Sempre leia o arquivo primeiro e **adicione/atualize apenas a seção `## Governança Global — RepoLens & Documentação`** de forma idempotente.

---

## 3. Modelo de Conteúdo para a Regra Global Permanente

Bloco enxuto e idempotente que deve ser inserido no arquivo global de regras do agente:

```markdown
## Governança Global — RepoLens & Documentação
- **Escopo:** aplica-se automaticamente a qualquer repositório que contenha `docs/ROADMAP*.md`, `ROADMAP*.md`, `docs/roadmap.manifest.json` ou `tools/repolens` (e durante a instalação do RepoLens em novos projetos).
- **Acionamento Obrigatório da Skill `repolens`:**
  1. **Ao iniciar tarefa relevante:** marcar `` `@status:doing` `` e assinar `` `@agent:<Nome Legível do Modelo>` `` no `ROADMAP*.md`.
  2. **Ao final de TODO planejamento** (arquitetura, spec, sprint, plano técnico): invocar a skill global `repolens` para registrar/atualizar fases, `@mod:`, `@sub:`, tasks, sub-tasks, `@prio:`, `@area:`, `@agent:` e `@tl:` sequencial, além de sincronizar a documentação de planejamento.
  3. **Ao final de TODA entrega** (feature, bugfix, refatoração, release, PR): invocar a skill global `repolens` para marcar `- [x]`, atualizar sub-tasks, `@status:`, `@blocker:`, `@agent:`, incrementar `@tl:` em novas tasks descobertas e atualizar a documentação do projeto afetada pela mudança (`README.md`, `CHANGELOG.md`, `docs/`).
- **Preservação e Segurança:** nunca destruir ou sobrescrever `ARCHITECTURE.md`, `ADRs`, `specs/` ou históricos; operar de forma incremental (baixo custo de tokens); nunca usar `git push --force` ou `git reset --hard` destrutivo em `main`/`master`.
- **Definição de Pronto (DoD Global):** nenhum planejamento e nenhuma entrega estão concluídos enquanto o RepoLens (`ROADMAP*.md`) e a documentação correspondente não refletirem fielmente o estado real do repositório.
```

---

## 4. Modelo de Conteúdo para a Skill Global `repolens/SKILL.md`

Quando o agente criar `<dir-global-skills>/repolens/SKILL.md` (ou copiar diretamente de [`skills/repolens/SKILL.md`](../repolens/SKILL.md)), a skill resultante deve cobrir os **4 fluxos essenciais**:

1. **Fluxo 1 — Onboarding Inicial (1x por projeto):**
   - Mapear módulos reais (`@mod:`) e submódulos reais (`@sub:`) a partir da estrutura de código (pastas, crates, workspaces, serviços).
   - Reconciliar roadmaps/docs existentes com `git log --oneline -n 60` sem destruir `ARCHITECTURE.md`, `ADRs` ou `specs/`.
   - Padronizar frontmatter YAML, tags inline e atribuir IDs lógicos `@tl:01`, `@tl:02`, ... (ou `@tl:1.1`, `@tl:1.2`) em ordem arquitetural (*fundação → core → módulos principais → integrações → backlog*).
   - Criar `docs/roadmap.manifest.json`, rodar `history.py . --since-roadmap` quando disponível e injetar o bloco `## Governança do Roadmap (RepoLens)` nos arquivos de agentes do repositório (`AGENTS.md`, `CLAUDE.md`, `.agent/rules/GEMINI.md`, `.cursor/rules/`, `.github/copilot-instructions.md`).

2. **Fluxo 2 — Sincronização ao Final de Todo Planejamento:**
   - Adicionar ou refinar as fases, módulos (`@mod:`), submódulos (`@sub:`), tasks (`- [ ]`) e sub-tasks no `ROADMAP*.md`.
   - Preencher `@prio:`, `@area:`, `@status:todo` (ou `backlog`), `@agent:<Modelo>` e incrementar `@tl:` a partir do maior ID existente no arquivo.
   - Atualizar ou criar a documentação de planejamento correspondente (`docs/`, `plans/`, `specs/`) garantindo coerência 1:1 entre plano e roadmap.

3. **Fluxo 3 — Sincronização ao Final de Toda Entrega:**
   - Marcar `- [x]` nas tasks e sub-tasks concluídas e atualizar `@status:` (`done`, `review`, ou `blocked` + `@blocker:<motivo>`).
   - Assinar/manter `@agent:<Nome Legível do Modelo>` (ex.: `Gemini 4 Neon`, `Claude Opus 4.5`, `Claude Sonnet 4.5`, `GPT-5`).
   - Registrar eventuais follow-ups ou dívidas técnicas descobertas durante a entrega com `@tl:` incrementado.
   - Atualizar `docs/roadmap.manifest.json` se novos arquivos `ROADMAP*.md` forem criados e regenerar `roadmap.history.json` (`python <caminho-repolens>/history.py . --since-roadmap`) quando aplicável.
   - Revisar e atualizar de forma objetiva a documentação do projeto impactada pela entrega (`README.md`, `CHANGELOG.md`, guias em `docs/`) sem apagar registros históricos ou ADRs.

4. **Fluxo 4 — Atualização de Projetos Existentes (`v1.4.1+`):**
   - Atualizar o visualizador (`git submodule update --remote tools/repolens` ou `git -C <pasta-repolens> pull`).
   - Fazer backfill de `@tl:` preservando 100% das tasks e sub-tasks existentes.
   - Atualizar o bloco de governança local nos arquivos de agentes do repositório.

---

## 5. Checklist de Verificação da Configuração Global

Antes de encerrar a execução do Prompt Universal, o agente deve validar:

- [ ] A skill global `repolens/SKILL.md` foi criada/atualizada no diretório global correto do agente.
- [ ] A regra global `## Governança Global — RepoLens & Documentação` foi adicionada sem sobrescrever regras pré-existentes do usuário.
- [ ] A regra exige explicitamente chamar a skill `repolens` **ao final de todo planejamento** e **ao final de toda entrega**, mantendo **RepoLens + documentação** sincronizados.
- [ ] Os caminhos exatos dos arquivos criados/editados foram informados ao usuário.
