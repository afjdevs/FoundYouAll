# Direção artística

[Design do jogo](GAME_DESIGN.md) · [Decisões técnicas](TECHNICAL_DECISIONS.md) · [Roteiro](ROADMAP.md)

## Direção aprovada

A ilustração é panorâmica, em 2D, detalhada e com aparência de desenho manual. A perspectiva é frontal e levemente elevada. Traços finos, delicados e predominantemente uniformes acompanham arquitetura estilizada, com pouco sombreamento e poucas texturas.

A referência visual aprovada é uma cidade panorâmica com arquitetura densa em camadas, traços muito finos e pouca textura. O mapa terá composição e layout próprios. A arquitetura e o ambiente oferecem esconderijos naturais, com gatos camuflados em escala visual coerente e variedade de poses, cores, raças e expressões.

## Camadas e cor aprovadas

- Produzir recursos originalmente coloridos e controlar o preto e branco com shaders.
- Organizar a composição em camadas conceituais de fundo, arquitetura, ambiente, elementos móveis e animais. Usar subcamadas onde sobreposição ou profundidade exigirem.
- Manter recursos animados independentes e evitar a duplicação integral da mesma imagem em versões colorida e monocromática.
- Delimitar áreas orgânicas seguindo a arquitetura e a geografia. Cada área ganha cor ao completar suas descobertas.
- Preservar a qualidade dos traços originais durante a coloração.

## Elementos móveis e coloração aprovados

Cada objeto móvel tem uma área lógica. Ela determina quando o objeto ganha cor, mesmo quando ele atravessa outra parte do cenário. Um gato encontrado permanece colorido qualquer que seja o estado do suporte que o transporta.

Como exemplos de vínculos, um ônibus pode pertencer à rua, um barco ao rio e um balão à região superior, quando a composição justificar. Os limites e vínculos exatos ficam para o planejamento artístico.

Os movimentos ambientais devem enriquecer a composição sem gerar poluição visual. Os elementos móveis não devem ocultar animais de maneira permanente ou injusta.

## Amostra aprovada de Cats in London

A amostra é uma rua londrina com aproximadamente quatro edifícios, cafeteria, cabine telefônica, vegetação e mobiliário urbano. Inclui ônibus, pedestres, balão, cinco gatos escondidos e duas áreas orgânicas de coloração. A composição definitiva da amostra e a do mapa completo ficam para o planejamento artístico.

## Aprovação conceitual e abordagem de produção

A primeira arte conceitual deve ser aprovada antes da produção definitiva dos recursos gráficos. A escolha da abordagem permanece em aberto e depende da avaliação das opções raster, vetorial e híbrida.
