# RepoLens

Organize os roadmaps de vários repositórios em um painel local. A Visão Orbital mostra o progresso de cada módulo. O Kanban grava as mudanças nos arquivos Markdown quando você conecta uma pasta com permissão de escrita.

## Instalação

1. Baixe o [ZIP da versão mais recente](https://github.com/Matheus-Boone/repolens/releases/latest) e extraia a pasta inteira. Também é possível clonar o repositório com `git clone https://github.com/Matheus-Boone/repolens.git`.
2. Para usar diretamente, abra `repolens.html` no Chrome ou Edge. Para instalar como aplicativo, siga a seção abaixo.
3. Abra **Projetos → Adicionar pasta**. Selecione a raiz de um repositório com `docs/ROADMAP*.md` ou a própria pasta que contém os roadmaps. Autorize leitura e escrita para editar pelo painel.
4. Repita para os outros projetos. O botão **↗** abre outra guia. O lápis renomeia o cadastro e **×** remove a entrada e sua cópia local do navegador, preservando os arquivos de origem.

O aplicativo pode ficar em uma única pasta no computador e atender projetos de qualquer linguagem. Para mantê-lo dentro de um repositório, extraia o pacote em `tools/repolens/`. Mantenha `vendor/` e os arquivos do PWA ao lado do HTML.

## Instalar como PWA

Use Python 3.9 ou mais recente. No Windows, dê dois cliques em `RepoLens.pyw` para iniciar em segundo plano e abrir o navegador padrão. Se a extensão não estiver associada ao Python, execute `pythonw RepoLens.pyw` na pasta extraída. A cada abertura, o inicializador verifica se o servidor do RepoLens já está ativo e reutiliza a instância.

Para executar pelo terminal em qualquer sistema, use `python serve.py` e abra o endereço exibido. Ctrl+C encerra o servidor iniciado no terminal. A versão em segundo plano encerra ao sair da sessão do Windows.

No Chrome ou Edge, abra **Projetos → Instalar RepoLens** quando disponível ou use a opção de instalação do navegador. Na janela instalada, clique com o botão direito no ícone da barra de tarefas do Windows e escolha **Fixar na barra de tarefas**. Após reiniciar o computador, abra `RepoLens.pyw` para iniciar o servidor novamente.

### Como a porta é escolhida

- Na primeira execução o servidor tenta `127.0.0.1:8765`. Se outro aplicativo estiver usando a porta, o sistema escolhe uma livre. A escolha fica salva em `%LOCALAPPDATA%\RepoLens\port.txt` no Windows e em `~/.config/RepoLens/port.txt` nos demais sistemas.
- Se a porta salva estiver ocupada por outro programa, o RepoLens avisa e preserva o endereço. Libere essa porta e abra novamente para manter o acesso à biblioteca e ao PWA instalados.
- Para escolher outra porta, execute por exemplo `python serve.py --port 8877`. A porta fica salva após uma abertura bem-sucedida. O navegador mantém os projetos e a instalação do PWA separados por endereço e porta. Retorne à porta anterior pelo mesmo comando para recuperar o acesso à biblioteca original.

O servidor escuta em 127.0.0.1 e expõe apenas o aplicativo e os exemplos incluídos. Após o primeiro carregamento, o service worker guarda a interface e os gráficos para uso offline. Os exemplos HTTP precisam do servidor. Para atualizar, substitua os arquivos, inicie o servidor no mesmo endereço e feche todas as janelas do app após carregar a atualização. Também é possível hospedar a pasta em HTTPS.

## Projetos e armazenamento

- **Pasta conectada** usa a API de arquivos do navegador. O painel procura primeiro em `docs/` e depois na raiz selecionada. A cada três segundos verifica os roadmaps. Ao mover um cartão ou criar uma tarefa, o app grava no Markdown. Se outra guia mudou o arquivo, atualize antes de tentar a edição novamente.
- **Importar .md** aceita vários arquivos de um projeto de uma só vez, inclusive por arraste. O navegador guarda a cópia importada. Alterações nesse modo ficam na sessão. Para salvar novas tarefas, use o download oferecido ou conecte a pasta.
- O IndexedDB guarda referências às pastas e cópias dos roadmaps no perfil do navegador. Ao recarregar, cada guia restaura seu projeto. Ao iniciar sem um projeto indicado, o app tenta abrir o último selecionado. Se a permissão expirar, use **Reconectar**. Se a pasta mudou de lugar, adicione a nova pasta.
- Use o mesmo perfil e endereço. A abertura por arquivo, por localhost e por HTTPS usa armazenamentos distintos. Limpar os dados do site remove os cadastros. O endereço da guia contém um identificador local e só funciona com a mesma biblioteca.
- **HTTP** lê `roadmap.manifest.json`. O servidor incluído serve os exemplos. Para servir o próprio manifesto, use um servidor estático com os arquivos acessíveis e abra `repolens.html?manifest=../../docs/roadmap.manifest.json`, ajustando o caminho. O formato é `{"files":["./ROADMAP.md","./ROADMAP_API.md"]}`.

## Preparar a documentação

Um arquivo `docs/ROADMAP.md` mínimo pode ter este conteúdo.

```markdown
---
project: Meu projeto
module: Plataforma
color: "#6366f1"
---

## Fase 1 — Fundação
- [ ] Validar cadastro `@sub:Contas` `@status:doing` `@prio:alta`
  - [x] Desenhar formulário
  - [ ] Testar envio
```

Confira a [especificação](ROADMAP_SPEC.md) e os [exemplos](examples/). Para organizar documentos existentes com o Codex, copie a pasta inteira [skills/repolens](skills/repolens/) para `~/.codex/skills/repolens` ou para `.agents/skills/repolens` no projeto. Abra uma nova sessão e peça:

> Use $repolens para analisar a documentação deste projeto e organizar os roadmaps por módulo, preservando as entregas e os links de origem.

## Usar o painel

- **Visão Orbital** mostra progresso no núcleo, módulos nos círculos maiores e submódulos nas órbitas. Mais perto do módulo significa maior conclusão. O tamanho considera os roadmaps e arquivos locais referenciados por links, com deduplicação.
- Clique para ver tarefas, arraste para mover os nós e dê dois cliques para abrir o Kanban filtrado. Use a roda para zoom, arraste o fundo para navegar e pressione Esc para voltar.
- **Visão Geral**, **Kanban**, **Pendências** e **Fases** compartilham filtros. Use `/` para pesquisar e `C` para criar uma tarefa. Pendências permite exportar CSV e JSON.

## Licença

[MIT](LICENSE). A distribuição inclui [Chart.js 4.4.7](vendor/Chart.LICENSE.md) para gráficos locais. As fontes [Plus Jakarta Sans](vendor/plus-jakarta-sans.LICENSE) e [JetBrains Mono](vendor/jetbrains-mono.LICENSE) acompanham o aplicativo sob licença SIL OFL.
