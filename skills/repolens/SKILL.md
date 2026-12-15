---
name: repolens
description: Analise a documentação de um repositório e prepare ou atualize os arquivos ROADMAP*.md para o RepoLens. Use quando o usuário quiser organizar, migrar ou validar fases, módulos e tarefas para o mapa orbital, Kanban e demais visões do RepoLens, em qualquer linguagem.
---

# Preparar um projeto para o RepoLens

Identifique a raiz do projeto solicitado e leia suas instruções locais. Localize o README, os ROADMAP*.md, o manifesto, índices de documentação, planos, ADRs e listas de entregas. Ignore dependências, artefatos de build, segredos e os exemplos da distribuição do RepoLens. Em monorepos, respeite a separação entre projetos e módulos definida pela equipe.

## Decidir o que registrar

- Use o nome real do projeto em `project` e uma divisão funcional estável em `module` e `@sub:`. Preserve os identificadores, decisões e nomes que os documentos já usam.
- Extraia compromissos, pendências e entregas comprovadas. Um parágrafo descritivo ou exemplo de código não é uma tarefa. Vincule a origem com links relativos e mantenha a documentação original no lugar.
- Compare por identificador, título e escopo antes de criar tarefas. Em nova execução, atualize a entrada correspondente. Preserve edições manuais, notas, subtarefas e datas. Se o pedido for apenas diagnóstico, entregue os achados sem alterar arquivos.
- Mantenha o estado registrado quando houver evidência conflitante e informe a divergência. Não invente responsáveis, prazos, prioridades nem conclusões. Para uma demanda real ainda sem planejamento, use backlog.

## Escrever no formato lido pelo painel

Use a pasta existente de roadmaps ou crie `docs/`. Mantenha os módulos do mesmo projeto na mesma pasta, cada um em `ROADMAP.md` ou `ROADMAP_<MODULO>.md`. Use UTF-8 e metadados escalares simples no início do arquivo. Adapte este exemplo ao conteúdo encontrado.

```markdown
---
project: Portal da equipe
module: Atendimento
color: "#06b6d4"
---

## Fase 1 — Triagem [id:triagem]
**Objetivo:** Permitir a classificação de solicitações.

- [ ] Classificar solicitações `@sub:Entrada` `@status:doing` `@prio:alta`
  > Contexto em [Plano de triagem](planos/triagem.md)
  - [x] Definir categorias
  - [ ] Validar formulário

**Critério de Conclusão:** A equipe consegue classificar uma solicitação.
```

- Use títulos de fase de nível 2 ou 3. Uma tarefa raiz começa na coluna zero. Indente subtarefas e descrições com dois espaços, sem linha vazia depois da raiz.
- Use `[x]` para concluídas, com `@status:done` se explícito. Use `[ ]` para `backlog`, `todo`, `doing`, `review` ou `blocked`. Separe as tags em crases individuais. Use `@blocker:` quando houver impedimento conhecido.
- Prioridades aceitas em `@prio:` são `critica`, `alta`, `media` e `baixa`. Tags opcionais incluem `@area:`, `@agent:`, `@owner:`, `@due:AAAA-MM-DD` e `@est:`. Consulte ROADMAP_SPEC.md da distribuição se disponível.
- Para uso HTTP, atualize o manifesto existente ou crie `roadmap.manifest.json` se solicitado, com caminhos relativos ao próprio manifesto, por exemplo `{"files":["./ROADMAP.md","./ROADMAP_API.md"]}`. Preserve entradas válidas e evite duplicatas.

## Conferir a entrega

Confira links locais, fases, nomes dos módulos, duplicidades e consistência entre checkboxes e status. Compare tarefas raiz e concluídas por módulo antes e depois. Se houver RepoLens disponível, abra os arquivos no painel e confira o resultado com o parser do app. Informe arquivos modificados, totais, evidências conflitantes e verificações pendentes. Limite as alterações à documentação e ao manifesto pedidos.
