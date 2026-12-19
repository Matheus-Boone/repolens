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
