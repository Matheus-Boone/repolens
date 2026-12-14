---
project: Meu Projeto
module: Core App
color: "#6366f1"
owner: equipe
---

# Roadmap — Core App

## Fase 1 — Fundação [id:fase-1]
**Objetivo:** Colocar a arquitetura base, banco de dados e autenticação em produção.

- [x] **1.1 Setup inicial e Docker Compose** `@sub:Infra & Core` `@prio:alta` `@area:infra` `@owner:equipe`
- [x] **1.2 Modelagem de domínio e migrations** `@sub:Infra & Core` `@prio:critica` `@area:backend` `@owner:equipe`
- [ ] **1.3 Autenticação RBAC e perfis de acesso** `@sub:Segurança` `@status:doing` `@prio:alta` `@area:backend` `@owner:ana` `@due:2026-12-22`
  > Login, sessões seguras e permissões granulares por papel.
  - [x] Tela de login e validação de credenciais
  - [x] Middleware de autorização por papel
  - [ ] Auditoria de ações sensíveis

**Critério de Conclusão:** Usuários autenticam com perfis isolados e ambiente rodando em produção.

## Fase 2 — Operação & Dashboards [id:fase-2]
**Objetivo:** Entregar telas operacionais e métricas em tempo real.

- [ ] **2.1 Kanban operacional em tempo real** `@sub:Pipelines` `@status:review` `@prio:alta` `@area:frontend` `@owner:lucas`
- [ ] **2.2 Exportação de relatórios PDF** `@sub:Orçamentos` `@status:todo` `@prio:media` `@area:backend` `@owner:ana`
- [ ] **2.3 Integração de webhooks externos** `@sub:Integrações` `@status:blocked` `@prio:critica` `@area:infra` `@owner:equipe` `@blocker:Aguardando liberação de IP no parceiro`
- [ ] **2.4 Aplicativo mobile offline-first** `@sub:Mobile` `@status:backlog` `@prio:baixa` `@area:frontend`
