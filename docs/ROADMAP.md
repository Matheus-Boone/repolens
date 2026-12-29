---
project: RepoLens
module: RepoLens
color: "#6366f1"
---

# Roadmap do RepoLens

## V2 — Planejamento [id:v2-plano]

- [x] **Definir a arquitetura e a migração gradual** `@mod:Core` `@sub:Arquitetura` `@tl:10.1` `@status:done` `@prio:alta` `@area:dados` `@agent:GPT-6`
  - [x] Conferir o fluxo atual de leitura, edição e histórico.
  - [x] Documentar o contrato, as etapas e os critérios de aceite para revisão.

## V2 — Dados e ferramentas [id:v2-dados]

- [ ] **Medir a v1 e fixar casos de referência** `@mod:Core` `@sub:Desempenho` `@tl:10.2` `@status:todo` `@prio:alta` `@area:qa` `@agent:GPT-6`
  - [ ] Cobrir exemplos, formatos legados e uma massa de 2.000 tarefas.
  - [ ] Medir abertura, ciclos ociosos, alteração isolada e custo do histórico Git.
- [ ] **Criar o motor JSONL, índice SQLite e CLI central** `@mod:Core` `@sub:Persistência` `@tl:10.3` `@status:todo` `@prio:alta` `@area:backend` `@agent:GPT-6`
  - [ ] Validar esquema, IDs estáveis, sequência lógica e reconstrução do índice.
  - [ ] Implementar summary, list, add, update e done com testes de concorrência.
- [ ] **Migrar projetos v1 com reversão e histórico contínuo** `@mod:Core` `@sub:Migração` `@tl:10.4` `@status:todo` `@prio:critica` `@area:dados` `@agent:GPT-6`
  - [ ] Simular, converter e conferir campos, notas, links e subtarefas antes de arquivar.
  - [ ] Testar interrupção, reexecução, restauração e continuidade da timeline Git.

## V2 — Integração e adoção [id:v2-adocao]

- [ ] **Integrar API local e painel v1/v2** `@mod:Painel` `@sub:Sincronização` `@tl:10.5` `@status:todo` `@prio:alta` `@area:frontend` `@agent:GPT-6`
  - [ ] Restringir a API aos projetos autorizados e separar a atualização do Git.
  - [ ] Validar sincronização incremental, edição, visualizações e leitura sem servidor.
- [ ] **Validar o piloto e atualizar a governança dos agentes** `@mod:Integrações` `@sub:Onboarding` `@tl:10.6` `@status:todo` `@prio:alta` `@area:qa` `@agent:GPT-6`
  - [ ] Comparar o piloto em cópia de projeto real com a v1 e ensaiar a reversão.
  - [ ] Alinhar skills, regras e guias para detectar v1 e v2 antes da adoção.
- [ ] **Oferecer MCP e exportação Markdown opcionais** `@mod:Integrações` `@sub:Agentes` `@tl:10.7` `@status:backlog` `@prio:baixa` `@area:ia` `@agent:GPT-6`
  - [ ] Expor as operações da CLI pelo MCP com os mesmos controles.
  - [ ] Gerar Markdown somente para consulta e impedir reimportação automática.

## Comunidade — Divulgação da v1.4.4 [id:comunidade-144]

- [x] **Atualizar o tour visual e apresentar a proposta da v2** `@mod:Documentação` `@sub:README` `@tl:10.8` `@status:done` `@prio:alta` `@area:ux` `@agent:GPT-6`
  - [x] Conferir as capturas publicadas e refazer o tour com dados de demonstração.
  - [x] Revisar os guias em inglês e português e distinguir a versão atual da proposta.
