# Especificação do Padrão RepoLens (`ROADMAP_SPEC.md`)

O **RepoLens** trata arquivos Markdown (`ROADMAP*.md`) como um banco de dados estruturado (*Docs-as-a-Database*), legível por humanos, versionável no Git e facilmente editável por agentes de IA.

---

## 1. Cabeçalho Frontmatter (YAML)

No topo de cada arquivo `ROADMAP*.md`:

```yaml
---
project: Nome do Projeto
module: Nome do Módulo Principal (ex: Plataforma, Atendimento)
submodule: Submódulo Padrão (opcional — ex: Orçamentos, Pipelines, Segurança)
color: "#6366f1"
owner: responsavel-padrao
default_area: backend
---
```

- `project`: título exibido no topo do painel.
- `module`: **Módulo Principal** (nível 1 da árvore na sidebar).
- `submodule` *(opcional)*: **Submódulo** padrão das tasks deste arquivo (quando omitido, use `@sub:` inline por task).
- `color`: cor hexadecimal do módulo nos gráficos, barras e cards.
- `owner` / `default_area` *(opcionais)*: valores padrão quando a task não declara `@owner:` ou `@area:`.

---

## 2. Fases (`##` ou `###`)

Cada seção com tasks vira uma **Fase** nos gráficos, filtros e visão de Roadmap:

```markdown
## Fase 1 — Fundação [id:fase-1]
**Objetivo:** Descrever o resultado esperado da fase.

- [ ] ...

**Critério de Conclusão:** Condição objetiva para dar a fase como entregue.
```

> Seções puramente conceituais sem checkboxes (`- [ ]` / `- [x]`) são ignoradas automaticamente pelo parser para não poluir os gráficos.

---

## 3. Tasks e Tags Inline

Cada task raiz é um checkbox Markdown padrão (`- [ ]` ou `- [x]`), enriquecido com tags inline entre crases `` `@chave:valor` ``:

```markdown
- [ ] **0.3 Harness de Diagnóstico** `@sub:Integração Opa!` `@status:doing` `@prio:critica` `@area:backend` `@agent:Gemini 4 Neon` `@tl:03` `@due:2026-12-20` `@est:2d`
  > Descrição breve da entrega (opcional).
  - [x] Sub-task concluída
  - [ ] Sub-task pendente
```

### Tabela de Tags Suportadas

| Tag | Valores aceitos | Comportamento |
| :--- | :--- | :--- |
| `@mod:` (ou `@module:`) | Livre (ex.: `Motor Gráfico`, `API`, `Gestão`, `Core`) | Sobrescreve o `module:` do frontmatter para suportar **múltiplos módulos principais em um único arquivo `.md`** (ideal para monorepos/workspaces). |
| `@sub:` (ou `@submodule:`) | Livre (ex.: `Orçamentos`, `Pipelines`, `Segurança`, `Fiscal`, `Campanhas`) | Define o **Submódulo** dentro do Módulo Principal (nível 2 na árvore da sidebar, filtros e gráficos). Padrão: `submodule` do frontmatter ou `Sem submódulo`. |
| `@tl:` | Sequencial (`01`, `02`, `03`) ou hierárquico (`1.1`, `1.2`, `2.1`) | Define a ordem na **Timeline Lógica de IA** usada na animação da Visão Orbital e do Modo Fluxo (ordenação natural/numérica). No onboarding de repositórios existentes, a IA atribui IDs lógicos fictícios por importância arquitetural (*fundação → core → módulos principais → integrações → backlog*) e incrementa em novas entregas. Quando omitida, o RepoLens gera um fallback determinístico (`tl-auto-01`, `tl-auto-02`, ...) ordenado logicamente para que nenhum nó quebre a animação. |
| `@status:` | `backlog`, `todo`, `doing`, `review`, `blocked`, `done` | Se omitida e o checkbox for `[x]`, vira `done`. Se `[ ]`, infere pelo nome da seção (`Em Andamento` → `doing`, `Backlog`/`Inbox` → `backlog`, `Bloqueado` → `blocked`, `Revisão` → `review`, padrão → `todo`). |
| `@prio:` | `critica`, `alta`, `media`, `baixa` | Padrão: `media`. |
| `@area:` | Livre (ex.: `backend`, `frontend`, `infra`, `ia`, `dados`, `ux`, `fiscal`, `comercial`) | Padrão: `default_area` ou `geral`. |
| `@agent:` (ou `@owner:`) | Nome legível do modelo de IA ou humano (ex.: `Gemini 4 Neon`, `Claude Opus 4.5`, `Claude Sonnet 4.5`, `GPT-5`) | Identifica qual agente de IA (ou pessoa) está executando ou entregou a task. O viewer colore automaticamente o indicador por família de modelo (Gemini, Claude, GPT) e permite filtrar/graficar por agente. |
| `@due:` | Data ISO `YYYY-MM-DD` | Exibida na tabela e nos cards do Kanban. |
| `@blocker:` | Texto livre dentro de crases: `` `@blocker:Aguardando API` `` | Destaca o card em vermelho e lista em **Atenção Imediata**. |
| `@est:` | Estimativa livre (ex.: `4h`, `2d`, `5pts`) | Exibida no modal de detalhes da task. |

---

## 4. Progresso Automático por Sub-tasks

Checkboxes indentados abaixo de uma task raiz (`  - [x]` / `  - [ ]`) calculam automaticamente o percentual de conclusão da task nos cards do Kanban e na Tabela.

---

## 5. Timeline Lógica (`@tl:`) vs. Histórico Git (`roadmap.history.json`)

O RepoLens separa claramente a **animação visual de arquitetura** do **histórico técnico do Git**:

1. **Timeline Lógica de IA (`@tl:`) — Animação Orbital e Modo Fluxo:**
   - A animação de Timeline da Visão Orbital e do Modo Fluxo **não** puxa commits Git anteriores à adoção do RepoLens.
   - Os passos da animação seguem a sequência lógica definida pela tag `@tl:` (ex.: `@tl:01`, `@tl:02`, `@tl:1.1`, `@tl:1.2`), atribuída pela IA no onboarding conforme a importância arquitetural do projeto e incrementada nas entregas seguintes.
   - Nós/tasks sem `@tl:` recebem automaticamente um ID determinístico de fallback (`tl-auto-01`, `tl-auto-02`, ...), garantindo narrativa visual coerente sem quebrar a animação.

2. **Histórico Git e Últimos Ajustes (`roadmap.history.json`) — Aba Git & Timeline e Diffs:**
   - O card **Últimos Ajustes** e a aba técnica **Git & Timeline** combinam diffs em tempo real no navegador com o arquivo opcional `roadmap.history.json`, gerado localmente (custo zero de tokens) pelo script determinístico `history.py`:

```bash
python history.py /caminho/do/repositorio
# Opcional: filtrar eventos de código para apenas commits após o 1º ROADMAP*.md
python history.py /caminho/do/repositorio --since-roadmap
```

O script lê apenas metadados do Git (`git log` de `ROADMAP*.md` + `--numstat` dos commits de código) e gera marcos enxutos pós-onboarding, snapshots por módulo/submódulo e o Git Graph completo — marcando commits anteriores ao primeiro `ROADMAP*.md` com `"preRoadmap": true` para que consumidores possam ignorá-los de forma limpa.
