# Direção artística

[Design do jogo](GAME_DESIGN.md) · [Decisões técnicas](TECHNICAL_DECISIONS.md) · [Roteiro](ROADMAP.md)

## Excelência artística

A excelência artística é um pilar central e inegociável do Found You All!. A qualidade das ilustrações constitui um dos principais diferenciais competitivos do produto. Nenhum cenário deverá ser aprovado exclusivamente por sua viabilidade técnica, facilidade de produção ou velocidade de desenvolvimento. A qualidade visual terá prioridade sobre a quantidade de conteúdo e o cronograma de produção.

A ambição é alcançar e, quando possível, superar a qualidade visual das referências do gênero, preservando uma identidade própria. Limitações das ferramentas atuais orientam a investigação de alternativas de produção.

## Direção aprovada

A ilustração é panorâmica, em 2D, detalhada e com aparência de desenho manual. A perspectiva é verdadeiramente frontal, com câmera distante. A profundidade vem de escala relativa, composição e sobreposição, preservando a nitidez em todos os planos. Traços finos, delicados e orgânicos acompanham uma arquitetura urbana variada.

A arquitetura 2D é estilizada e simplificada, com contornos pretos extremamente finos, delicados e uniformes, interiores brancos e riqueza obtida pela composição. O mapa terá composição original. As decisões expressas da FYA-03A.6 prevalecem sobre as novas referências, seguidas da documentação compatível. As sete novas imagens são prioritárias para traço, estilização, gatos e integração. A FYA-03A.5 serve exclusivamente de referência secundária para distância de câmera, escala geral e abrangência urbana.

## Biblioteca de referências

A [biblioteca de referências](../references/README.md) e o [catálogo](../references/CATALOG.json) são as fontes para seleção de imagens por etapa. Use a composição homologada para geometria e, para nitidez, consulte a imagem da embarcação (`FYA-REF-NITIDEZ-EMBARCACAO`). A referência da embarcação se aplica exclusivamente à definição dos contornos. Exemplos negativos e estudos históricos servem à revisão dentro da finalidade registrada.

## Identidade cultural e geográfica

Cada mapa deve ter identidade cultural, arquitetônica e geográfica imediatamente reconhecível, inclusive para quem não conhece seu título. Integrar marcos, arquitetura, transporte e figuras culturais à vida urbana e aos percursos de exploração. Uma interpretação condensada pode reorganizar a geografia real e deve preservar as características reconhecíveis dos elementos representados.

A futura composição definitiva de Cats in London deve incluir Big Ben (Elizabeth Tower), London Eye, um ônibus vermelho de dois andares e a Guarda Real britânica. Tower Bridge, cabines telefônicas vermelhas, táxis londrinos, Buckingham Palace, Rio Tâmisa, entradas do metrô, pubs tradicionais, arquitetura histórica e outros elementos culturais podem entrar conforme a harmonia da composição. A cor característica será estudada após a aprovação dos contornos.

## Line Art inicial

O estado inicial tem a aparência de um livro de colorir panorâmico. O fundo e as superfícies internas são brancos. A arquitetura conserva os detalhes representados por linhas, com antialiasing permitido. A profundidade vem da composição, da perspectiva, das sobreposições e da organização espacial. Preenchimentos cinza, sombras projetadas, sombreamento, gradientes, hachuras de sombra e texturas tonais ficam excluídos do estado inicial. A mesma diretriz se aplica aos gatos e aos demais elementos.

| Grupo FYA-03A.6 | Diretriz |
|---|---|
| Formato | Arte-mestra de 8192 × 4096 pixels, horizontal 2:1 |
| Câmera | Vista predominantemente frontal, mantendo distância e abrangência da FYA-03A.5 |
| Zoom | Vista integral a 1×, limite de 4× relativo à vista integral |
| Line Art | Traços pretos muito finos, interiores brancos, arquitetura estilizada, profundidade sem sombra |
| Proporções | Adulto de 1,75 m como referência local |
| Gatos | Exatamente 50, estilizados e integrados aos apoios, sem biblioteca ou mínimo de poses |
| Composição e ambiente | Ilustração integral e identidade londrina. Separação técnica, movimento e coloração após homologação, nas etapas correspondentes |

## Camadas e coloração progressiva

- Produzir e aprovar primeiro a ilustração original em Line Art.
- Depois da aprovação artística, estudar a aplicação de cores com preservação integral dos contornos. A separação técnica dos recursos e a implementação da coloração progressiva na Godot ficam para estudo posterior.
- Organizar a composição em camadas conceituais de fundo, arquitetura, ambiente, elementos móveis e animais. Usar subcamadas onde sobreposição ou profundidade exigirem.
- Depois da homologação artística, avaliar a separação dos recursos animados e evitar a duplicação integral da mesma imagem em versões colorida e monocromática.
- Delimitar áreas orgânicas seguindo a arquitetura e a geografia. Cada área ganha cor ao completar suas descobertas.
- Preservar a qualidade dos traços originais durante a coloração.

## Elementos móveis e coloração aprovados

Cada objeto móvel tem uma área lógica. Ela determina quando o objeto ganha cor, mesmo quando ele atravessa outra parte do cenário. Um gato encontrado permanece colorido qualquer que seja o estado do suporte que o transporta.

Como exemplos de vínculos, um ônibus pode pertencer à rua, um barco ao rio e um balão à região superior, quando a composição justificar. Os limites e vínculos exatos ficam para o planejamento artístico.

Os movimentos ambientais devem enriquecer a composição sem gerar poluição visual. Os elementos móveis não devem ocultar animais de maneira permanente ou injusta.

## Estudo técnico de Cats in London

A amostra da FYA-03A é uma rua londrina com aproximadamente quatro edifícios, cafeteria, cabine telefônica, vegetação e mobiliário urbano. Inclui ônibus, pedestres, balão, cinco gatos escondidos e duas áreas orgânicas de coloração. Seu uso fica restrito ao estudo artístico e técnico. A organização e a consistência entre variantes foram aprovadas tecnicamente, e a composição não recebeu aprovação artística.

## Redefinição artística de Cats in London

A FYA-03A.1 explorou uma composição londrina original em escala representativa do primeiro mapa jogável, com exatamente 50 gatos planejados e áreas orgânicas definidas pela arquitetura e pela geografia. O estudo foi concluído sem aprovação artística definitiva. A FYA-03A.2 concluiu o estudo de alternativas panorâmicas em Line Art. Bracken Viaduct, a proposta C, foi escolhida como referência evolutiva de perspectiva, escala relativa e linguagem de traços. A composição definitiva permanece em aberto.

A FYA-03A.3 estudou a composição urbana e o Line Art em escala de cidade, com câmera mais distante e maior aproveitamento vertical. O estudo foi concluído e a composição definitiva continua em aberto. A FYA-03A.4 investigou a hipótese modular em um trecho urbano experimental. Big Ben, um ônibus londrino de dois andares e um integrante da Guarda Real testam a preservação de sinais culturais em módulos independentes. O estudo modular foi concluído, com lacunas de acabamento.

Na FYA-03A.5, a proposta integral usa um quadro experimental horizontal de 8192 × 4096 px, proporção 2:1. A maior dimensão de um gato adulto inteiramente visível tem como referência experimental 80 a 120 px. Oclusão e perspectiva podem alterar a dimensão visível sem reduzir artificialmente o animal. As dimensões da composição, a resolução nativa das fontes e o detalhe efetivo são avaliados separadamente.

Na FYA-03A.6, a composição integral substitui a produção por blocos independentes. Arquitetura, pessoas, veículos, monumentos e exatamente 50 gatos devem compartilhar perspectiva, proporções e linguagem visual. Os estudos anteriores ficam como registros históricos. A biblioteca de gatos e o mínimo de poses distintas foram abandonados. Os gatos são simples, simpáticos e estilizados, com anatomia-base consistente, traço muito fino, interior branco e sem textura de pelagem. A variedade vem principalmente dos esconderijos, das poses adequadas e das orientações.

Mostrar os gatos sobre superfícies capazes de sustentá-los, com escala, gravidade e sobreposição coerentes. Ocluir apenas o suficiente para que a parte visível ainda seja reconhecível como um gato.

Representar na composição os elementos do futuro ambiente vivo, incluindo a London Eye integrada e vias capazes de receber veículos e pedestres. A separação técnica, fundos de oclusão, máscaras e preparação para animação ficam para depois da homologação artística. Refinamentos locais da mesma arte-mestra são permitidos.

## Aprovação conceitual e abordagem de produção

A composição da FYA-03A.6 foi bem avaliada como referência interna de evolução e aguarda homologação. O responsável apontou perda de nitidez do cenário, diferença de contorno em relação aos gatos, necessidade de refinamento dos apoios e interesse em ampliar a extensão urbana. Os contornos do gato na janela da embarcação são a referência mínima de definição e acabamento do cenário. O peso pode variar coerentemente com escala e plano, sem perda perceptível que comprometa a qualidade em toda a faixa de zoom homologada.

A produção seguirá três fases. Primeiro, homologar a composição integral do cenário sem gatos. Depois, homologar individualmente os 50 gatos em seus apoios e esconderijos, com IDs permanentes de 01 a 50. Por fim, consolidar a mestra preservando as aprovações e submeter alterações relevantes a nova revisão. A separação técnica e a coloração permanecem posteriores. A FYA-03A.7 investiga o padrão e não executa nenhuma dessas fases integralmente.

A primeira arte conceitual deve ser aprovada antes da produção definitiva dos recursos gráficos. As opções raster, vetorial e híbrida foram avaliadas nos estudos históricos. A reconstrução regional com correções localizadas é a abordagem preliminar aprovada para continuidade.

Na FYA-03A.8, a candidata à primeira homologação é uma composição integral sem gatos. O desenho dá continuidade visual às arcadas, ao jardim da Guarda, ao café, ao mercado coberto e às margens do Tâmisa. A composição foi gerada como uma única ilustração e refinada por contornos vetoriais, com redesenho da embarcação e do ônibus. O zoom evidencia junções densas na arquitetura e nos gradis que ainda precisam de avaliação artística. A homologação do cenário antecede qualquer desenho ou posicionamento de gatos.

## Produção regional atual

A composição integral expandida da FYA-04.1.1 é a referência homologada de Cats in London. A–J e parte de K estão aprovadas para reaproveitamento após a FYA-04.2.4, com cobertura de 67,79%. L permanece preservada para recuperação posterior. Pequenas imperfeições nas emendas seguem para acabamento. Trabalhar por limites naturais, manter proporções e contornos finos e comparar primeiro plano, intermediário e distante sob a mesma câmera. As divisões são instrumentos de produção e não definem áreas de coloração nem limitam trajetórias. A aprovação individual dos 50 animais será feita sobre imagens contextualizadas em seus esconderijos. Consulte o [pipeline de produção](MAP_PRODUCTION_PIPELINE.md).

Todo cenário precisa da aprovação explícita do desenvolvedor nos cinco pontos abaixo para ser considerado definitivo.

1. **Composição urbana** — perspectiva, arquitetura, profundidade e escala.
2. **Line Art** — qualidade dos contornos, nitidez e ausência de sombras.
3. **Coloração** — paleta, harmonia e impacto da transformação visual.
4. **Animais e esconderijos** — anatomia, diversidade, naturalidade e dificuldade.
5. **Validação dentro do jogo** — zoom, animações, desempenho e experiência visual.
