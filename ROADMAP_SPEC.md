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
- [ ] **0.3 Harness de Diagnóstico** `@sub:Integração Opa!` `@status:doing` `@prio:critica` `@area:backend` `@agent:Gemini 4 Neon` `@due:2026-12-20` `@est:2d`
  > Descrição breve da entrega (opcional).
  - [x] Sub-task concluída
  - [ ] Sub-task pendente
```

### Tabela de Tags Suportadas

| Tag | Valores aceitos | Comportamento |
| :--- | :--- | :--- |
| `@mod:` (ou `@module:`) | Livre (ex.: `Motor Gráfico`, `API`, `Gestão`, `Core`) | Sobrescreve o `module:` do frontmatter para suportar **múltiplos módulos principais em um único arquivo `.md`** (ideal para monorepos/workspaces). |
| :--- | :--- | :--- |
| `@sub:` (ou `@submodule:`) | Livre (ex.: `Orçamentos`, `Pipelines`, `Segurança`, `Fiscal`, `Campanhas`) | Define o **Submódulo** dentro do Módulo Principal (nível 2 na árvore da sidebar, filtros e gráficos). Padrão: `submodule` do frontmatter ou `Sem submódulo`. |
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

## 5. Histórico Git e Últimos Ajustes (`roadmap.history.json`)

O RepoLens exibe o card **Últimos Ajustes** na Visão Orbital combinando duas fontes:
1. **Tempo real (no navegador):** diffs automáticos detectados quando tasks são criadas, iniciadas, concluídas, bloqueadas ou têm sub-tasks marcadas.
2. **Histórico Git (custo zero de tokens):** arquivo opcional `roadmap.history.json` gerado localmente na mesma pasta dos `ROADMAP*.md` pelo script determinístico `history.py`:

```bash
python history.py /caminho/do/repositorio
```

O script lê apenas metadados do Git (`git log` de `ROADMAP*.md` + `--numstat` dos commits de código) e gera marcos enxutos de execução + snapshots por módulo/submódulo.
