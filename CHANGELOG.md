# Em preparação

- **Tour visual** — Novas capturas da v1.4.4 nos READMEs em inglês e português, incluindo o modo Fluxo e uma seção sobre a futura v2.
- **Documentação** — [Plano técnico da v2](docs/PLANO-V2.md) e [roadmap](docs/ROADMAP.md) para revisão. A versão atual continua usando Markdown.

# RepoLens 1.4.4

- **Correção no Modo Fluxo para projetos grandes (40+ módulos/grupos):** corrigido o esmagamento vertical dos cards na Coluna 2 (`flex-shrink: 0`), scroll vertical seguro sem cortar o topo nem colidir com o `#orbitDock`, e sincronização em tempo real das curvas Bezier e do flare com o scroll (ocultando curvas de itens fora da área visível).
- **Prompts de Atualização (`v1.4.4`):** READMEs (EN/PT-BR) e skills atualizados para a nova versão.
- **PWA (`sw.js` v1.4.4):** cache atualizado para a nova patch release.

# RepoLens 1.4.3

- **Visão Orbital como um sistema solar:** o projeto é o sol, os módulos são planetas iluminados por ele e os submódulos são luas em anéis regulares. Os módulos ocupam órbitas elípticas (menores por dentro, maiores por fora), com rastro de luz, e o fundo traz estrelas e nebulosas com paralaxe, também no tema claro. A posição não muda quando o status de uma task muda.
- **Câmera na GPU:** zoom e deslocamento do mapa movem a imagem pronta e refazem a nitidez ao parar, sem redesenhar os textos a cada quadro.
- **Nomes dentro dos círculos:** até duas linhas; a fração do submódulo aparece no hover, na seleção ou com zoom.
- **Tamanho pelo número de tasks:** antes, o tamanho dependia da quantidade de arquivos vinculados.
- **Brilho dos submódulos só para exceções:** bloqueados e em andamento; concluídos ficam apenas com o anel verde.
- **Paginação no painel lateral:** cada grupo de status mostra 8 tasks por página, e `Atenção Imediata` mostra 4, agora com o total real. A página é mantida durante o auto-sync.
- **Tasks expandidas no mapa:** títulos ficam para fora do anel e não se cruzam mais.
- **Agrupamento de concluídos:** módulos com mais de 15 submódulos reúnem os concluídos em um nó `+N concluídos`, que abre e recolhe com um clique. A busca mostra todos.
- **PWA (`sw.js` v1.4.3):** cache atualizado para a nova patch release.

# RepoLens 1.4.2

- **Skill Universal de Configuração Global (`skills/repolens-global/SKILL.md`):** nova skill agnóstica de IA que entrega o **Prompt Universal** (PT-BR e EN), mapa de caminhos globais por agente (Antigravity, Claude Code, Codex, Cursor, Windsurf, GitHub Copilot, Cline/Roo Code) e modelos idempotentes de skill + regra global para manter RepoLens e documentação sempre atualizados.
- **Auto-Sincronização ao Final de Todo Planejamento e de Toda Entrega:** atualização do contrato de governança e da Fase B em `skills/repolens/SKILL.md` para acionar a skill `repolens` obrigatoriamente ao iniciar tarefas relevantes, ao final de todo planejamento e ao final de toda entrega.
- **Documentação (`README.md` e `README.pt-BR.md`):** adição do **Prompt Universal — Configuração Global do Agente** em destaque ao lado dos prompts de onboarding e atualização.
- **PWA (`sw.js` v1.4.2):** cache atualizado para a patch release `v1.4.2`.

# RepoLens 1.4.1

- **Redesign Cinematográfico do Modo Fluxo:** palco 3 colunas totalmente centralizado, **Orbe Circular 4 camadas** (`280×280px`) com espectrograma radial de 80 raios, contraste de palco na Coluna 2 com **feixe duplo** e **flare radiante em 3 camadas**, e **Arco Semi-Circular profundo** na Coluna 3 com anel duplo luminoso, micro-medidor colorido de 3 pontos, partículas assíncronas e paginação suave (`▲ 1–15 ▼`).
- **Efeito Apple Dock Magnification (Wave Hover):** ampliação fluida por proximidade do cursor (curva gaussiana GPU-only, 60fps, com onda nos elementos vizinhos e respeito a `prefers-reduced-motion` e `@media (hover: hover)`) aplicado no Arco e Cards do Modo Fluxo, Dock de KPIs, Toolbar, Régua Vertical da Timeline, Sidebar, Drawer `#selection` (incluindo as 15 barras degradê), `Atenção Imediata`, `Últimos Ajustes`, Kanban e Tabela.
- **Documentação, Skills e Prompts (`v1.4.1`):** READMEs (EN/PT-BR) e skills atualizados com os novos recursos visuais e prompts de atualização `v1.4.1`.
- **PWA (`sw.js` v1.4.1):** cache atualizado para a nova patch release.

# RepoLens 1.4.0

- **Dual Dashboard (`[Orbital | Fluxo]`):** novo modo **Árvore de Fluxo Horizontal** em 3 colunas com agrupamento **`Módulos | Submódulos | Fases | Status`** (padrão `Módulos` no nível Projeto), curvas Bezier semânticas animadas e drill-down direto da Visão Orbital ou do drawer `#selection`.
- **Expansão Física Big Bang + Botão `Replay`:** motor `requestAnimationFrame` 60fps que expande fisicamente órbita principal, módulos e submódulos a partir do núcleo `(0, 0)` na primeira carga, no botão **`Replay`** e a cada passo da Timeline, com respeito a `prefers-reduced-motion`.
- **Ambient Living System & Zoom Suave de Câmera:** loops sutis contínuos (com pausa automática em aba inativa e toggle `Animação em loop` em `Grafo`) e interpolação suave de câmera (`animateViewTo`) ao focar hubs/nós, mantendo câmera estável durante a reprodução da Timeline.
- **Timeline Lógica de IA (`@tl:`):** nova tag inline `@tl:01`, `@tl:02`, `@tl:1.1` (com fallback determinístico `tl-auto-01` quando omitida) conduzindo a **régua vertical de Timeline** na lateral esquerda com velocidade padrão **`2×`** (`1×`/`2×`/`4×`), 100% desacoplada de commits Git pré-RepoLens.
- **Dock Flutuante de KPIs + Atenção Imediata & Drawer `#selection`:** dock inferior glassmórfico com 4 KPIs em `tabular-nums` animados, painel expansível de bloqueios/críticas e drawer direito remodelado com **gráfico de no máximo 15 barras em degradê**, grid `2×2` de KPIs e ações **Ver em Fluxo / Kanban**.
- **Extrator Git (`history.py --since-roadmap`):** suporte a `@tl:`, campo `firstRoadmapTs`, marcação `"preRoadmap": true|false` em commits de código e nós do Git Graph, e flag opcional `--since-roadmap` para filtrar eventos anteriores ao primeiro `ROADMAP*.md`.
- **Documentação, Skills e Prompts de 1 Clique:** prompts revisados de **Instalação/Onboarding** e **Atualização** (EN e PT-BR) em `README.md`, `README.pt-BR.md`, `ROADMAP_SPEC.md` e `skills/repolens/SKILL.md` (100% portável entre Linux/macOS/Windows).
- **PWA (`sw.js` v1.4.0):** cache atualizado para a nova versão.

# RepoLens 1.3.0

- **Tema Catppuccin Mocha (Conforto Ocular):** 3ª variante nativa com superfícies azul-acinzentadas quentes (`#1e1e2e`), texto suave (`#cdd6f4`) e tons pastéis para status e prioridades.
- **Theme Studio (Temas Personalizados):** modal completo de Aparência para criar, editar, duplicar, excluir e exportar/importar temas (`.json`), com preview ao vivo, derivação automática de tons e contraste a partir de 5 cores essenciais, seeds prontos (Mocha, Obsidian, Dracula, Zinc Dark, Light) e seção avançada de cores semânticas.
- **Gráficos dinâmicos:** `Chart.js` e `meta[name="theme-color"]` leem automaticamente os tokens CSS do tema ativo.
- **Correção de zoom em mapas grandes:** removido o teto fixo de `2.5x` na Visão Orbital; o zoom máximo agora é dinâmico conforme o tamanho do `viewBox` (até `20x`), com indicador percentual e otimização de fluidez durante zoom/pan.
- **Painel de Personalização do Grafo (estilo Obsidian):** controles salvos no `localStorage` para fade de rótulos por zoom, tamanho dos nós, espessura das linhas, ocultar 100% concluídos, anéis de órbita dos módulos, anel tracejado da órbita principal (com toggle e slider de opacidade, padrão `35%`) e frações.
- **Grupos de Cores Automatizados:** modos *Módulo*, *Saúde / Risco*, *Agente IA (`@agent:`)*, *Área técnica* e *Grupos personalizados* com auto-geração de regras, legenda interativa e destaque por clique.
- **Funções Interativas na Visão Orbital:** Local Graph em 3º nível (expandir tasks individuais como micro-satélites via botão ou `Alt+Clique`), física configurável (repulsão e rigidez da órbita), fixação de nós (Pin / `Shift+Soltar`) e Timelapse cronológico do projeto (`Play/Pause`, scrubber e velocidades `1×`/`2×`/`4×`).
- **PWA (`sw.js` v1.3.0):** cache atualizado para a nova versão.

# RepoLens 1.0.1

- A pastinha lateral abre Projetos. Use Adicionar pasta para conectar um novo repositório.
- No Windows, abra `RepoLens.pyw` para iniciar o servidor em segundo plano e reutilizar a instância existente.
- A primeira abertura escolhe uma porta livre. As próximas preservam o endereço, com aviso em caso de conflito. Use `python serve.py --port 8877` para definir outra porta.

# RepoLens 1.0.0

- Biblioteca local para vários projetos, restauração ao recarregar e abertura por guia.
- Visão Orbital com física, seleção circular, detalhes por nó e duplo clique para filtrar o Kanban.
- Instalação como PWA, interface offline e servidor local com lista de arquivos permitidos.
- Verificação de conflitos ao editar roadmaps em várias guias.
- Skill do Codex para estruturar documentos e exemplos de roadmaps.

Extraia o ZIP inteiro. Abra `repolens.html` ou execute `python serve.py` para instalar o aplicativo. Consulte o README para configurar o primeiro projeto.
