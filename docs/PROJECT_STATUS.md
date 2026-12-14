# Found You All! · Continuidade do projeto

## Ponto de retomada

- Projeto da AFJ Devs, repositório público `afjdevs/FoundYouAll`. Primeiro protótipo completo planejado para Android, Cats in London.
- Último marco artístico aprovado para aproveitamento: **FYA-04.2.4**, com **67,79%** de cobertura. A–J e parte de K estão homologadas para aproveitamento. L foi preservada para recuperação posterior. O acabamento global e a homologação no Android permanecem pendentes.
- **FYA-04.2.3.3** validou a recuperação seletiva. **FYA-04.2.4.1** prepara a [biblioteca de referências](../references/README.md) para revisão e versionamento autorizado.
- Próxima etapa: **FYA-04.2.5**, sujeita à autorização expressa da Direção.
- Branch observada: `work`. HEAD publicado: `565a341dca4df406a2db0f48d58ae8001f817af7`. A base histórica do checkpoint FYA-04.2.3.1 foi `20a69434443bfe004c7dbef7b94caf64c4fe5884`.

## Fontes oficiais para consulta

Ler [AGENTS.md](../AGENTS.md), [Map Production Pipeline — v0.1](MAP_PRODUCTION_PIPELINE.md), [Game Design](GAME_DESIGN.md), [Direção Artística](ART_DIRECTION.md), [Decisões Técnicas](TECHNICAL_DECISIONS.md), [Roadmap](ROADMAP.md) e o [guia das ferramentas](../tools/map_production/README.md). As aprovações consolidadas nesses documentos incluem documentação, produto, proposta de checkpoints e regras para arte, som, distribuição e validação.

## Inventário de produção privada

Os caminhos abaixo são relativos ao diretório extraído do checkpoint.

| Etapa | Evidência e caminho |
| --- | --- |
| FYA-04.1.1 | `privado/FYA-04.1.1/01_Composicao_Expandida.png`, composição-mestra homologada de 1774 × 887 px |
| FYA-04.2.1 | `privado/FYA-04.2.1/`, regiões A/B nativas, integração anterior, planejamento, zoom, coordenadas e relatório |
| FYA-04.2.2 | `privado/FYA-04.2.2/`, A+B corrigida, procedimento, máscaras no script, coordenadas e evidências |
| FYA-04.2.3 | `privado/FYA-04.2.3/`, regiões C–F, integração parcial com alfa, planejamento e testes estáticos de zoom e de planos |
| Referências e parâmetros | `privado/referencias/`, `privado/parametros/` e `privado/scripts_originais/`, embarcação, composição anterior, prompts recuperáveis, entradas e scripts originais |

A integração parcial A–F preserva A+B corrigida e cobre **35,8%** da composição descontadas as sobreposições. A tela de trabalho tem 6489 × 3244 px. A referência global de 12288 × 6144 px é experimental. O sistema de coordenadas e as máscaras estão em `privado/FYA-04.2.3/09_Coordenadas_Regionais_Atualizadas.json` e no script de encaixe. Ferramentas portáveis ficam em `tools/map_production/`. Os arquivos confirmam a produção e as medidas. As aprovações de continuidade foram comunicadas pela direção e estão registradas neste checkpoint.

A montagem vigente é a referência privada `FYA-LON-INTEGRACAO-AK`, identificada no [catálogo](../references/CATALOG.json). O lote incremental da FYA-04.2.4 acompanha nativos, máscaras, coordenadas, scripts e pranchas.

## Backup e restauração

Recuperar `FoundYouAll-FYA-04.2.3-Production-Checkpoint.zip` da entrega privada FYA-04.2.3.1, ou reunir todas as partes descritas no `RESTORE_AND_RESUME.md` que acompanha o pacote. Usar o manifesto de hashes e o commit-base identificado. Uma cópia do código-base para consulta offline acompanha o pacote. Restaurar o overlay `repo/` num checkout isolado da base e manter `privado/` ao lado. O backup e seus recursos privados ficam fora do repositório. A pasta de downloads da sessão é apenas o local da entrega. Guardar uma cópia privada independente para garantir recuperação posterior.

## Pendências e limites

- Reconstrução integral, acabamento das pequenas diferenças entre fachadas, linhas de passeio e frisos, e junção das bordas pendentes. Manter a escala natural e a nitidez distante.
- Nenhum dos 50 gatos definitivos foi aprovado individualmente ou inserido nessa composição. A coloração, as animações, o áudio, a jogabilidade e a preparação técnica de distribuição ainda estão pendentes.
- Tamanho, memória, desempenho, zoom, proporções de tela, orientação e instalação offline ainda requerem validação Android. Asset Delivery e Billing continuam hipóteses de integração.
- A montagem incremental da FYA-04.2.4 foi reproduzida na sessão de produção. A disponibilidade de seus insumos deve ser conferida a cada retomada. Seed e parâmetros internos de geração do ImageGen não estão disponíveis. Os PNGs nativos preservados permitem reproduzir a integração.
- A recuperação seletiva foi homologada. A continuidade dos binários da biblioteca depende de uma cópia privada acessível ao executor. O catálogo registra referências históricas ainda sem arquivo recuperado.

## Critérios de retomada

Confirmar o HEAD e o estado do Git, consultar o catálogo e o pipeline e verificar os hashes dos insumos privados. Verificar a reprodução e a preservação dos pixels da integração vigente quando restaurada. Revisar as áreas pendentes em suas coordenadas globais. A FYA-04.2.5 depende da autorização expressa da Direção.
