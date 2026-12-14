# Design do jogo

[Direção artística](ART_DIRECTION.md) · [Decisões técnicas](TECHNICAL_DECISIONS.md) · [Roteiro](ROADMAP.md)

## Identidade aprovada

**Found You All!** é uma marca da AFJ Devs. O título planejado na Google Play é **Found You All! Hidden Animals**. O jogo combina busca de animais escondidos, exploração visual e coloração progressiva em uma experiência relaxante, acessível e sem pressão.

Hidden Cats, da Nukearts, é referência de gameplay e traço. As ilustrações, os personagens, os layouts e os demais elementos visuais de Found You All! serão originais. A definição dos idiomas permanece pendente.

## Excelência artística

A excelência artística é um pilar central e inegociável do Found You All!. A qualidade das ilustrações constitui um dos principais diferenciais competitivos do produto. Nenhum cenário deverá ser aprovado exclusivamente por sua viabilidade técnica, facilidade de produção ou velocidade de desenvolvimento. A qualidade visual terá prioridade sobre a quantidade de conteúdo e o cronograma de produção.

Os cenários seguem os [cinco pontos de aprovação artística](ART_DIRECTION.md#aprovação-conceitual-e-abordagem-de-produção).

Cada cidade deve ser identificável visualmente sem depender do título do mapa. A composição integra seus sinais culturais, arquitetônicos e geográficos à exploração. Cats in London deve incluir Big Ben (Elizabeth Tower), London Eye, ônibus vermelho de dois andares e Guarda Real britânica. A [direção de identidade cultural e geográfica](ART_DIRECTION.md#identidade-cultural-e-geográfica) admite condensar a geografia real preservando os elementos que tornam a cidade reconhecível.

## Exploração e descoberta aprovadas

- Explorar cenários 2D amplos e detalhados, em perspectiva verdadeiramente frontal.
- Mover a câmera com um dedo, fazer zoom com pinça e tocar uma vez para descobrir um animal. A câmera não gira e permanece limitada às bordas do cenário.
- Encontrar 50 animais de uma única espécie por mapa padrão. O primeiro protótipo jogável completo é Cats in London, em escala representativa de um mapa oficial, com exatamente 50 gatos adultos. A quantidade de áreas orgânicas segue a composição.
- Integrar gatos simples, estilizados e simpáticos diretamente aos esconderijos. Manter anatomia-base consistente e variar situações, poses e orientações conforme o ambiente. A escala aparente pode variar com perspectiva, pose e oclusão. A biblioteca e a quantidade mínima de poses distintas foram abandonadas.
- Os gatos começam estáticos. Quando transportados por um elemento móvel, acompanham o suporte e permanecem estáticos em relação a ele. Cada descoberta dispara uma animação breve e conta uma única vez.

### Câmera

- Distinguir toque, arraste e pinça para evitar descobertas acidentais durante a movimentação.
- O zoom mínimo deve permitir ver o cenário completo. O zoom máximo deve permitir uma busca confortável pelos detalhes.
- Para Cats in London, 1× enquadra o mapa inteiro em 2:1. O zoom máximo de 4× é o candidato principal. Comparar 2×, 3×, 3,5×, 4×, 4,5× e 5× com os mesmos gatos e esconderijos. A decisão equilibra nitidez, área visível e dificuldade, sem usar borramento como obstáculo. Homologar esse equilíbrio em teste do APK no celular do responsável pelo projeto.

### Posicionamento dos animais

Planejar os esconderijos manualmente e integrar cada animal à composição artística. Evitar distribuição aleatória indiscriminada e preservar a dificuldade justa e a acessibilidade dos esconderijos.

Cada gato precisa de apoio físico plausível, com gravidade, profundidade, oclusão e escala coerentes. Evitar atravessar superfícies ou reduzir artificialmente o tamanho para dificultar a busca. Na oclusão parcial, preservar pistas felinas reconhecíveis. A dificuldade vem da camuflagem e da composição do esconderijo.

### Distribuição inicial aprovada

| Dificuldade | Animais por mapa padrão |
|---|---:|
| Fácil | 15 |
| Média | 20 |
| Difícil | 12 |
| Muito difícil | 3 |
| **Total** | **50** |

A classificação de cada esconderijo é uma hipótese a validar em playtests. A distribuição pode ser ajustada após esses testes. Todos os animais precisam ser visíveis e alcançáveis em condições justas.

## Progressão visual aprovada

1. O cenário e os animais começam em Line Art, com contornos sobre superfícies brancas, sem preenchimentos cinza, sombras ou sombreamento.
2. Cada animal encontrado recebe suas cores, acompanhado de “Found you!”.
3. A área inteira ganha cor quando todos os seus animais são descobertos. As áreas seguem a arquitetura e a geografia do cenário. O número de áreas e a quantidade de animais em cada uma variam.
4. Ao encontrar os 50 animais de um mapa padrão, todo o mapa fica colorido e o jogo celebra com “FOUND YOU ALL!”.

### Feedback de descoberta

- Exibir “Found you!” próximo ao animal, com uma apresentação elegante, breve e não intrusiva.
- Usar uma animação característica da espécie, feedback sonoro e efeitos visuais discretos.
- Manter o animal visível e colorido após a descoberta. Evitar animações contínuas que prejudiquem a exploração.

### Celebração final

- Exibir “FOUND YOU ALL!” em destaque central.
- Usar uma celebração audiovisual mais elaborada que a descoberta individual e fazer uma transição suave para a conclusão do mapa.
- A tipografia, a duração, os efeitos e os sons definitivos permanecem em aberto.

## Ritmo e assistência aprovados

- A partida pode ser salva e retomada. A interface exibe o contador de animais encontrados e o ícone da espécie.
- O cronômetro serve apenas para estatísticas. A partida não tem limite de tempo, penalidade por toque incorreto, vidas, derrotas ou energia.
- O **HINT** move suavemente a câmera para a região aproximada de um animal ainda oculto, com destaque temporário. Ele considera a posição atual do animal, preserva a incerteza sobre o ponto exato e não aplica penalidade.
- Veículos, pedestres, balões e outros elementos podem se mover suavemente em ciclos orgânicos. Ônibus, barcos e balões podem transportar animais. O jogador deve conseguir encontrá-los sem reflexos rápidos, e nenhum gato pode ficar permanentemente inacessível.
- Cats in London prevê pedestres caminhando, ônibus, carros e táxis circulando, a London Eye em rotação lenta e um balão em movimento vertical suave. Animais em suportes móveis acompanham o suporte, têm identificação de toque e coloração próprias e devem voltar regularmente a posições acessíveis.

## Modelo comercial futuro

- Lançamento gratuito, com exatamente três mapas gratuitos completos, 50 animais por mapa padrão e 150 animais no total. Os mapas gratuitos oferecem a experiência completa de jogabilidade, sem anúncios.
- Cada DLC começa com três mapas completos, com 50 animais por mapa padrão. A compra única dá acesso permanente, sem assinatura, anúncios ou pay-to-win. Uma revisão futura da quantidade de mapas por DLC depende de aprovação.
- Preços-alvo de R$ 4,99 no Brasil e US$ 0,99 internacionalmente, sujeitos à validação regional, às políticas das lojas e à viabilidade econômica.
- A prioridade é homologar Cats in London como único protótipo jogável completo, com exatamente 50 gatos e qualidade representativa do produto final. Se aprovado, poderá integrar o lançamento como um dos três mapas gratuitos. A disponibilização pública do protótipo permanece em aberto. Os demais mapas dependem da homologação e de autorização explícita do desenvolvedor.

## Distribuição e interface

A instalação inicial inclui Cats in London. Os demais mapas gratuitos e adquiridos ficam disponíveis para download individual. Após baixar um mapa, é possível jogar offline, remover o conteúdo e baixá-lo novamente preservando o progresso. O produto não prevê servidores pagos nem custos recorrentes.

A interface será exclusivamente horizontal, adaptável a diferentes proporções e às duas orientações horizontais. Abrir horizontalmente mesmo com o bloqueio de rotação do Android é um requisito a validar. As soluções de entrega e compra continuam candidatas, conforme [Decisões técnicas](TECHNICAL_DECISIONS.md#distribuição-interface-e-homologação).

## Identidade sonora

Cada cidade terá trilha instrumental relaxante e contínua, com transições imperceptíveis. Em Londres, usar influência britânica discreta, piano suave e cordas delicadas, sem vocais, com referência de 60–80 BPM. Mapas de gatos terão cinco a oito miados discretos, acompanhados de efeito delicado e “Found you!”. A conclusão de área terá feedback sonoro especial, e a descoberta de todos os animais terá celebração audiovisual própria. Música e efeitos têm controles independentes, reprodução offline e sons não punitivos. Produzir ou licenciar os recursos para uso comercial sem custos recorrentes. A produção e a homologação do áudio estão pendentes.

## Pendências de design

Quantidade de usos, cooldown e economia de HINTs, idiomas, quantidade de expansões e continentes e sistema final de interface e menus. A revisão da quantidade de mapas por DLC é uma possibilidade futura.
