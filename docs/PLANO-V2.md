# RepoLens v2 — plano técnico para revisão

**Proposta • 10.1 do [roadmap](ROADMAP.md) • sem mudança na versão 1.4.4.**

A recomendação é manter as tarefas no Git, usar a CLI central para editá-las e tratar o SQLite como índice local descartável. Cada projeto escolhe quando migrar. O primeiro teste deve ser em uma cópia de um projeto grande. O uso diário do piloto depende de paridade verificada, restauração testada e edição pelo painel.

## O que vale medir primeiro

- Em [repolens.html](../repolens.html), `startAutoSyncLoop` sincroniza a cada 3 s com a página visível. `readFolder` e `loadFromHttpManifest` leem e interpretam os arquivos **antes** da comparação. Já existe uma verificação que evita reconstruir o painel se os dados forem iguais.
- A cada dois ciclos, quando há contexto Git, [serve.py](../serve.py) chama `build_history_payload` em [history.py](../history.py). Medir esse custo separadamente. Indexar tarefas por si só não acelera a reconstrução do histórico.
- O painel identifica tarefas por arquivo e linha. O histórico usa módulo, submódulo e título normalizados. Nenhuma dessas chaves é estável ao renomear ou mover tarefas. O migrador precisa de uma correspondência explícita.

## Contrato proposto

| Em cada projeto | Conteúdo e responsabilidade |
| --- | --- |
| `.repolens/config.json` | Versão do formato, projeto, módulos, cores, fases ordenadas com IDs, objetivos, critérios, padrões por origem e política de sequência de `tl`. |
| `.repolens/tasks.jsonl` | Uma tarefa raiz por linha UTF-8, com subtarefas ordenadas. IDs persistentes e independentes de título, posição e `tl`. |
| `.repolens/notes.md` | Quando houver texto livre, guardar blocos integrais, inclusive tabelas e código, com origem e posição. |
| `.repolens/migration.json` | Mapa entre caminhos e posições originais, chaves históricas, IDs e hashes das fontes. Sem caminhos absolutos. |
| `.repolens/cache.db*` | Índice SQLite e auxiliares ignorados pelo Git. Recriar se ausentes, inválidos ou incompatíveis com a revisão das fontes. |

Exemplo de linha em `tasks.jsonl` (ID abreviado para leitura)

```json
{"id":"T-a83c72d1","phaseId":"p-inbox","module":"BTECH_CHAT","submodule":"Inbox","title":"Filtrar conversas","description":"Ver [spec](../docs/inbox.md)","status":"doing","prio":"alta","area":"frontend","agent":"GPT-6","tl":"09.3","subtasks":[{"id":"S-51ac","title":"Cobrir combinações","done":false}]}
```

- Usar UUIDs completos e aceitar prefixos únicos na CLI. Preservar `due`, `est`, `blocker`, aliases, hashtags e metadados desconhecidos. `status` determina o checkbox raiz. Calcular progresso pelas subtarefas conforme a [spec v1](../ROADMAP_SPEC.md). Manter o destino dos links relativos ao mudar a pasta de origem.
- Manter `tl` como texto. Para novas tarefas, incrementar o maior valor em ordem numérica por segmento (`09.2 → 09.3`, `09 → 10`). Preservar valores antigos e ausências. Exigir política explícita se os estilos forem mistos. Validar colisões após merge, sem renumerar automaticamente.
- CLI, API e MCP compartilham um único motor Python central. Sob trava por projeto, reler a revisão, validar a operação e substituir o arquivo via temporário no mesmo diretório. Preservar as outras linhas. Se a revisão divergir, devolver conflito e pedir nova leitura. Alterações em vários arquivos exigem recuperação de interrupções. A trava local não resolve conflitos entre branches.
- Indexar ID, módulo, fase, status e `tl`. Consultar a revisão das fontes antes de servir o índice. Usar tamanho e horário de alteração como atalho, com hash na mudança, na verificação periódica e antes de gravar. Se o índice falhar, ler as fontes válidas. Se a fonte falhar, informar arquivo e linha e suspender gravações.

## Migração por projeto

Interface planejada, ainda indisponível. Executar primeiro a simulação. A migração efetiva cabe em um comando.

```powershell
python E:\tools\repolens\cli.py migrate D:\projetos\meu-projeto --dry-run
python E:\tools\repolens\cli.py migrate D:\projetos\meu-projeto
```

1. **Inventariar sem gravar.** Resolver manifestos da raiz e de `docs/`, caminhos relativos, entradas em texto ou objeto e arquivos avulsos. Deduplicar caminhos. Excluir a spec, exportações e arquivos arquivados. Mostrar ausências, ambiguidades e fontes não listadas. Exigir seleção se houver conjuntos distintos, como a demonstração em [examples/](../examples/) e o roadmap deste projeto. Recusar caminhos que saiam do repositório.
2. **Converter em área temporária.** Ler frontmatter, fases, checkboxes, citações, links e tags. Comparar as regras do painel e do histórico com casos de referência. O parser atual de histórico omite campos e pode juntar subtarefas homônimas. Conservar a ordem, ignorar checkboxes dentro de código e relatar todo bloco enviado a notas.
3. **Verificar antes de ativar.** Reler os arquivos gerados. Comparar contagens por origem, módulo e fase, cada campo normalizado, a ordem e o vínculo das subtarefas. Conferir cobertura dos blocos originais e os hashes dos arquivos de histórico. Divergências, IDs duplicados, vínculos inválidos ou fontes alteradas interrompem a operação sem mover originais. Informar arquivo, linha e diferença.
4. **Ativar e arquivar.** Com trava, repetir a verificação das fontes, registrar as operações para recuperação e publicar o conjunto validado. Acrescentar `/.repolens/cache.db*` ao `.gitignore` uma vez. Arquivar em `.repolens/archive/v1/` os originais selecionados, respectivos manifestos exclusivos e histórico associado, mantendo caminhos e bytes. Não mover fontes compartilhadas sem separá-las. Não apagar, criar commit nem sobrescrever uma v2 existente. Repetir a execução deve apenas conferir o resultado.
5. **Reverter.** Prever `rollback` com conferência de hashes, restauração dos caminhos e remoção apenas da regra de ignore criada pela migração. Preservar a v2 fora da descoberta ativa. Se houve edições posteriores, bloquear a reversão automática e apresentar o diff para reconciliação. Testar falhas em cada ponto de publicação.

Para a timeline Git, ler os caminhos históricos v1 até a transição e os IDs v2 depois dela. Usar o mapa de migração para evitar eventos artificiais de exclusão e recriação. Sinalizar correspondências ambíguas. Manter `--since-roadmap`, os eventos anteriores e a distinção entre commits e `tl`.

## Uso diário e compatibilidade

Comandos propostos na raiz de um projeto migrado com a CLI central

```powershell
$cli = 'E:\tools\repolens\cli.py'
python $cli summary
python $cli list --mod BTECH_CHAT --status doing --json
python $cli add --mod BTECH_CHAT --sub Inbox --phase p-inbox --title "Filtrar conversas" --prio alta
python $cli update T-a83c72d1 --status doing --agent GPT-6
python $cli done T-a83c72d1 --agent GPT-6
```

`summary` entrega contagens, bloqueios e próximos itens com limite. `add` devolve ID e `tl`. `update` também edita subtarefas e bloqueios. `done` informa pendências sem concluir subtarefas silenciosamente. Respostas estruturadas incluem revisão e erros distinguíveis por código de saída. O MCP opcional via entrada e saída padrão usa essas mesmas operações.

| Entrada | Comportamento planejado |
| --- | --- |
| Projeto v1 | Manter leitura e edição Markdown. Reutilizar o resultado por arquivo inalterado. Nunca migrar ao abrir. |
| Projeto v2 | Priorizar o par válido `config.json` + `tasks.jsonl`. Se incompleto ou incompatível, oferecer diagnóstico sem escrever na v1. Nunca somar arquivos legados à v2. |
| [Launcher](../RepoLens.pyw) + servidor local | Associar explicitamente uma raiz autorizada a um identificador local. O navegador não fornece o caminho absoluto da pasta selecionada. Consultar tarefas com filtros, `ETag` e resposta `304` sem mudanças. Exigir revisão nas escritas, validar origem e sessão e recusar caminhos arbitrários. Manter arquivos de projeto fora da lista pública. |
| HTML com pasta local | Selecionar a raiz para alcançar `.repolens/`. Se o navegador guardou apenas `docs/`, solicitar reconexão. Ler JSONL diretamente. Conservar o Kanban v1. Habilitar escrita direta v2 só após testar coordenação com a CLI. Até lá, editar pela CLI ou API. |
| HTTP estático / Pages | Leitura por URL explícita de arquivos publicados ou exportação Markdown. Não presumir que a hospedagem publique pastas ocultas. Excluir exportações da descoberta e dados de projeto do cache de [sw.js](../sw.js). |

## Sequência e critérios de aceite

| [Timeline](ROADMAP.md) | Entrega | Evidência para avançar |
| --- | --- | --- |
| 10.2 | Referência v1 e medições | Exemplos e massa de 2.000 tarefas. Medir abertura fria, 20 ciclos ociosos e uma edição em um arquivo. Separar leituras, parse, renderização e Git. Registrar mediana e p95 no mesmo ambiente. |
| 10.3 | Motor, índice e CLI | Mesmos resultados após excluir ou corromper o cache. Duas inclusões simultâneas sem perda ou colisão. Atualização obsoleta rejeitada. |
| 10.4 | Migração e histórico | Simulação sem escrita. Paridade campo a campo, reexecução segura, recuperação de interrupção, restauração byte a byte e histórico contínuo. |
| 10.5 | API e painel dual | Mesmo resultado em filtros, Fluxo, Orbital, tabela e Kanban. Em repouso, zero reinterpretações e reconstruções por tarefas inalteradas. Reutilizar histórico de commits enquanto as referências não mudarem e atualizar o estado da árvore de trabalho separadamente. |
| 10.6 | Piloto e governança | Comparar medições na cópia de um projeto real, testar ida e volta e validar edição diária. Atualizar skills distribuídas e global, regras de agentes e guias antes de adotar a v2 no primeiro projeto ativo. |
| 10.7 | Opcionais | MCP e `export-md` reproduzem os dados da CLI. Exportação marcada como gerada, sem alimentar o importador. |

**Sugestão para revisão** — começar por 10.2 e 10.3. Só liberar migração em projetos ativos após 10.6. Não há meta de segundos garantida antes das medições.
