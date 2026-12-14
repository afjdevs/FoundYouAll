# Regras de desenvolvimento de Found You All!

## Documentação e decisões

- No início de cada sessão, leia [PROJECT_STATUS.md](docs/PROJECT_STATUS.md) e [MAP_PRODUCTION_PIPELINE.md](docs/MAP_PRODUCTION_PIPELINE.md). Confira o HEAD, as alterações locais e a presença dos recursos privados antes de retomar.
- Em checkpoints autorizados, atualize o estado do projeto, as referências aos recursos e o procedimento de recuperação. Preserve originais, scripts de origem e alterações existentes.
- Mantenha os recursos artísticos de produção, referências e backups privados fora do checkout público. Confirme o escopo autorizado antes de versionar.

- Antes de implementar, consulte os documentos oficiais em `docs/`, incluindo o [design do jogo](docs/GAME_DESIGN.md), a [direção artística](docs/ART_DIRECTION.md), as [decisões técnicas](docs/TECHNICAL_DECISIONS.md) e o [roteiro](docs/ROADMAP.md).
- Respeite as decisões aprovadas. Mantenha hipóteses e propostas como tais até receber autorização para adotá-las.
- Trabalhe em etapas pequenas, controladas e verificáveis. Aguarde aprovação antes de avançar para uma nova etapa.
- Antes de elaborar prompts ou executar produção artística, consulte a [biblioteca de referências](references/README.md) e selecione os IDs pertinentes no [catálogo](references/CATALOG.json). Localize e examine os originais disponíveis, registre as referências consultadas e usadas e recupere os arquivos privados pelas fontes autorizadas antes de reportar ausência.
- Consulte as skills relevantes do AFJ Devs — Game Development Toolkit.

## Validação e relato

- Execute testes técnicos e validações visuais quando aplicáveis.
- Declare apenas os testes e verificações efetivamente realizados.
- Informe limitações, falhas, riscos e decisões tomadas sem orientação explícita.

## Dependências e escopo

- Use APIs pagas somente com autorização.
- Instale apenas dependências necessárias.
- Mantenha credenciais, tokens, senhas e outros segredos fora do repositório.
- Restrinja as alterações a este projeto. Preserve os demais projetos da AFJ Devs.

## Controle de versão

- Realize commits locais somente após autorização explícita.
- Após cada commit autorizado, informe o SHA completo e o estado da working tree.
- Realize push, merge, pull request, release ou deploy somente após autorização explícita.
