# Design do jogo

[Direção artística](ART_DIRECTION.md) · [Decisões técnicas](TECHNICAL_DECISIONS.md) · [Roteiro](ROADMAP.md)

## Identidade aprovada

**Found You All!** é uma marca da AFJ Devs. O título planejado na Google Play é **Found You All! Hidden Animals**. O jogo combina busca de animais escondidos, exploração visual e coloração progressiva em uma experiência relaxante, acessível e sem pressão.

Hidden Cats, da Nukearts, é referência de gameplay e traço. As ilustrações, os personagens, os layouts e os demais elementos visuais de Found You All! serão originais. A definição dos idiomas permanece pendente.

## Exploração e descoberta aprovadas

- Explorar cenários 2D amplos e detalhados, em perspectiva frontal levemente elevada.
- Mover a câmera com um dedo, fazer zoom com pinça e tocar uma vez para descobrir um animal. A câmera não gira e permanece limitada às bordas do cenário.
- Encontrar 50 animais de uma única espécie por mapa padrão. O primeiro mapa tem gatos, com variedade de poses, cores, raças e expressões, camuflagem integrada à composição e escala visual coerente.
- Os gatos começam estáticos. Quando transportados por um elemento móvel, acompanham o suporte e permanecem estáticos em relação a ele. Cada descoberta dispara uma animação breve e conta uma única vez.

### Câmera

- Distinguir toque, arraste e pinça para evitar descobertas acidentais durante a movimentação.
- O zoom mínimo deve permitir ver o cenário completo. O zoom máximo deve permitir uma busca confortável pelos detalhes.
- Os valores numéricos e o comportamento preciso do zoom serão definidos experimentalmente.

### Posicionamento dos animais

Planejar os esconderijos manualmente e integrar cada animal à composição artística. Evitar distribuição aleatória indiscriminada e preservar a dificuldade justa e a acessibilidade dos esconderijos.

### Distribuição inicial aprovada

| Dificuldade | Animais por mapa padrão |
|---|---:|
| Fácil | 15 |
| Média | 20 |
| Difícil | 12 |
| Muito difícil | 3 |
| **Total** | **50** |

A distribuição pode ser ajustada após playtests. Todos os animais precisam ser visíveis e alcançáveis em condições justas.

## Progressão visual aprovada

1. O cenário e os animais começam em preto e branco.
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

## Pendências de design

Quantidade de usos, cooldown, monetização e economia de HINTs, idiomas, quantidade final de mapas ou continentes e sistema final de interface e menus.
