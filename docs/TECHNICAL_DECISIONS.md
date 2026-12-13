# Decisões técnicas

[Design do jogo](GAME_DESIGN.md) · [Direção artística](ART_DIRECTION.md) · [Roteiro](ROADMAP.md)

## Base aprovada

| Item | Decisão |
|---|---|
| Repositório | `afjdevs/FoundYouAll` |
| Engine prevista | Godot 4.7.2 |
| Plataforma inicial | Android |
| Orientação | Horizontal (Landscape) |
| Apresentação | Cenário 2D, câmera restrita às bordas, deslocamento por toque, zoom por pinça e sem rotação |
| Recursos | Originais coloridos, monocromia controlada por shaders, composição em camadas e recursos animados independentes |
| Progresso | Salvar e retomar a partida, registrar cada descoberta uma vez e usar o tempo apenas para estatísticas |

O estado de cor do animal e o estado de conclusão da área lógica de seu suporte são independentes. A localização aproximada exibida pelo HINT precisa considerar a posição atual dos animais móveis.

## Hipóteses a testar

- A amostra com duas áreas permite avaliar a transição de cor e a independência entre a coloração dos gatos e a dos suportes móveis.
- Medições de peso dos recursos, consumo de memória e desempenho na amostra podem orientar os estudos do mapa completo. Os resultados da amostra não estabelecem sozinhos um orçamento para o mapa padrão.

## Propostas de validação

- Observar em Android a resposta ao pan e ao zoom, a fluidez das animações e dos shaders e a facilidade de tocar em gatos sobre suportes móveis. Registrar o aparelho e as condições da medição.
- Usar as medições da amostra para decidir quais opções de formato, compressão e carregamento merecem comparação em escala maior.

## Decisões pendentes

| Tema | Em aberto |
|---|---|
| Dimensões da arte | Resolução definitiva e proporção total do mapa |
| Organização e carregamento | Divisão de texturas em tiles e carregamento dinâmico |
| Recursos | Formatos, compressão definitiva e limite máximo em MB por mapa |
| Serviços | Cloud Save e outros serviços externos |
| Distribuição Android | Package Android definitivo |
| Produto | Quantidade de mapas ou continentes, monetização, anúncios, economia de HINTs, idiomas definitivos, interface e menus |

As decisões pendentes dependem de estudos, prototipagem e aprovação.
