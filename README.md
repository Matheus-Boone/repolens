# Roadmap Visual — Docs-as-a-Database

Um visualizador **em arquivo único (`roadmap-viewer.html`)**, zero-dependência e **100% agnóstico de linguagem** (funciona em projetos Rails, Python, Node, Go, Rust, PHP, etc.) que lê seus arquivos `ROADMAP*.md` dinamicamente como se fossem um banco de dados.

---

## Visualizações Incluídas

- **📊 Dashboard & Gráficos (Chart.js):** Rosca por Status, Barras Empilhadas por Fase, Pendências por Prioridade, Tasks por Área, painel de **Atenção Imediata** (bloqueios/críticas) e **Progresso por Módulo**.
- **🗂️ Kanban Interativo:** 6 colunas (`Backlog`, `A Fazer`, `Em Andamento`, `Em Revisão`, `Bloqueado`, `Concluído`) com **drag-and-drop**. No modo Pasta Local, arrastar um card **grava o novo `@status:` direto no arquivo `.md`**!
- **📋 Tabela de Pendências:** Toggle **Apenas Pendentes**, ordenação por qualquer coluna, modal com sub-tasks e exportação **CSV / JSON**.
- **🗺️ Roadmap por Fases:** Visão executiva por módulo e fase com objetivo, critério de conclusão e barra de progresso.
- **🌙 Tema Escuro & Claro** + **Filtros combináveis** + **Auto-sync a cada 3s**.

---

## Como usar em qualquer projeto

### Opção 1 — Sem servidor (Chrome / Edge via File System Access API)
1. Copie `roadmap-viewer.html` para dentro do seu projeto (ou clone este repo em `tools/roadmap-visual/`).
2. Abra `roadmap-viewer.html` no navegador.
3. Clique em **📂 Conectar Pasta `docs/`**.
4. Pronto! Ele lê todos os `ROADMAP*.md` da pasta, atualiza automaticamente a cada 3s quando você (ou um agente de IA) salva o arquivo, e permite editar status arrastando cards no Kanban.

### Opção 2 — Via servidor estático local (qualquer navegador)
Crie um `roadmap.manifest.json` apontando para os seus roadmaps:

```json
{
  "files": [
    "./ROADMAP.md",
    "./ROADMAP_OUTRO_MODULO.md"
  ]
}
```

Sirva a pasta com qualquer comando que você já tenha na máquina:

```bash
# Python
python -m http.server 8765

# ou Node
npx serve -l 8765
```

Depois abra `http://localhost:8765/roadmap-viewer.html` (ou passe outro manifesto via query string: `?manifest=../../docs/roadmap.manifest.json`).

### Opção 3 — Drag & Drop
Arraste um ou mais arquivos `.md` direto para a janela do navegador.

---

## Padrão da Documentação

Consulte [`ROADMAP_SPEC.md`](ROADMAP_SPEC.md) para ver todas as tags suportadas (`@status:`, `@prio:`, `@area:`, `@owner:`, `@due:`, `@blocker:`) e exemplos em [`examples/`](examples/).
