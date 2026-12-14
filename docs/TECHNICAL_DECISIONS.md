# Decisões técnicas

[Design do jogo](GAME_DESIGN.md) · [Direção artística](ART_DIRECTION.md) · [Roteiro](ROADMAP.md)

## Base aprovada

| Item | Decisão |
|---|---|
| Repositório | `afjdevs/FoundYouAll` |
| Engine prevista | Godot 4.7.2 |
| Plataforma inicial | Android |
| Orientação | Exclusivamente horizontal, com as duas orientações horizontais |
| Apresentação | Cenário 2D, câmera restrita às bordas, deslocamento por toque, zoom por pinça e sem rotação |
| Recursos | Originais em Line Art com superfícies brancas, sem preenchimentos cinza, sombras ou sombreamento. Aplicação de cores estudada após aprovação dos contornos. Composição em camadas e recursos animados independentes |
| Progresso | Salvar e retomar a partida, registrar cada descoberta uma vez e usar o tempo apenas para estatísticas |

O estado de cor do animal e o estado de conclusão da área lógica de seu suporte são independentes. A localização aproximada exibida pelo HINT precisa considerar a posição atual dos animais móveis.

## Hipóteses a testar

- Cats in London é o primeiro protótipo jogável completo, com exatamente 50 gatos e áreas definidas pela composição. A amostra anterior de cinco gatos e duas áreas fica registrada como estudo técnico concluído.
- Medições de peso dos recursos, consumo de memória e desempenho no protótipo poderão orientar o orçamento do mapa padrão.
- A FYA-03A.4 testa a hipótese de composição modular a partir de raster, vetor e preparação manual, em comparação com as gerações integrais anteriores. Separação, mascaramento, nitidez e memória no dispositivo alvo continuam sujeitos a validação.

O ensaio da FYA-03A.4 demonstrou a separação de módulos e o alinhamento sobre uma base vetorial. Diferenças de peso do traço, resíduos tonais, recorte e continuidade entre fachadas impedem concluir que o processo atinja a qualidade de produção. As pranchas de revisão e estimativas de memória são evidência preliminar. A escolha do processo e a validação em Android permanecem em aberto.

Na FYA-03A.5, a arte-mestra de referência ocupa 8192 × 4096 px (2:1), com revisão até 4× e 80 a 120 px como faixa experimental da maior dimensão de gatos adultos visíveis. O quadro de revisão não determina a resolução efetiva das fontes nem a arquitetura final de texturas. Elementos destinados a movimento devem ser preparados sobre fundos completos, com pontos de ancoragem, oclusão e vínculos estáveis de área.

A proposta integral usa fundo de 1774 × 887 px nativos interpolado para o quadro experimental, componentes independentes, roda vetorial e uma camada de exatamente 50 gatos. A inspeção estática até 4× mostra perda de definição em parte dos detalhes finos. A resolução efetiva de produção, a plausibilidade de todos os apoios, a legibilidade dos gatos ocluídos e o desempenho móvel precisam de validação adicional.

A FYA-03A.6 mantém 8192 × 4096 px, proporção 2:1 e zoom relativo de 1× a 4×. Usar o adulto de 1,75 m como referência proporcional comum, com porta de 2,10 m, gato sentado de 0,30 m, carro de 1,50 m, cabine de 2,50 m, ônibus de 4,40 m, poste de 4,00 m e pavimento de 3,00 m. Medir relações no mesmo plano. Separação técnica apenas após homologação artística. Distinção entre dimensões nominais, detalhe nativo e detalhe reconstruído é obrigatória. A nitidez efetiva e o desempenho em Android permanecem em aberto.

## Propostas de validação

A FYA-03A.7 compara 8192 × 4096 px e 12288 × 6144 px. A segunda dimensão aumenta 50% por eixo e 125% em pixels. A extensão urbana explorável é uma hipótese independente. A arte-mestra prioriza qualidade e editabilidade. O orçamento atual de produção e a validação em Android são descritos abaixo.

Foram ensaiados processamento raster, contorno vetorial e reconstrução híbrida seletiva. O casco vetorial melhorou a definição preservando o gato de referência na janela. O gradil raster manteve borramento visível, e a vetorização automática perdeu detalhes em frisos e folhagem. A unidade visual e o tempo de produção permanecem em avaliação. A homologação funcional de um único Cats in London com 50 gatos requer APK instalado no celular do responsável, com teste de zoom, nitidez, dificuldade, navegação, toques, coloração, movimentos, desempenho, estabilidade, memória e carregamento. A aprovação artística também é obrigatória.

- Observar em Android a resposta ao pan e ao zoom, a fluidez das animações e dos shaders e a facilidade de tocar em gatos sobre suportes móveis. Registrar o aparelho e as condições da medição.
- Após aprovar a arte e estudar a aplicação da cor, avaliar a separação dos recursos e as opções para coloração progressiva na Godot. Usar as medições do protótipo para decidir quais opções de formato, compressão e carregamento merecem comparação.

O candidato FYA-03A.8 exporta a 12288 × 6144 px a partir de curvas vetoriais derivadas de um desenho integral de 1774 × 887 px, com correções vetoriais localizadas. A resolução da exportação define a amostragem da borda. O desenho de origem limita os detalhes reconstruídos. As simulações em três resoluções de tela comparam 1×, 3,5×, 4×, 4,5× e 5×. A nitidez em movimento, a dificuldade e o limite de zoom requerem validação em APK no aparelho do responsável. A mestra editável permanece separada dos futuros recursos de produção.

## Distribuição, interface e homologação

- Instalação inicial com Cats in London. Outros mapas gratuitos ou adquiridos podem ser baixados individualmente, removidos e baixados de novo com o progresso preservado. Cada pacote usa o motor compartilhado e inclui seus recursos de arte e som. O conteúdo instalado funciona offline, sem servidores pagos ou custos recorrentes.
- Google Play Asset Delivery é candidato para distribuição. Google Play Billing é candidato para compra única e direitos de acesso. A compatibilidade e a integração com a Godot ainda exigem validação.
- A interface serve às duas orientações horizontais e a diferentes proporções. A abertura horizontal independentemente do bloqueio de rotação do Android é requisito a verificar no aparelho. A orientação vertical fica fora do produto.
- Conteúdo otimizado com referência de 20 MB e **limite de 30 MB por mapa**. Medir download, espaço instalado e memória separadamente. Os arquivos-fonte e os backups ficam fora desse orçamento.
- Meta de 60 FPS e referência mínima de estabilidade de 30 FPS. A homologação exige validar desempenho, tamanho, zoom e nitidez do mapa no dispositivo Android, com APK instalado.
- O espaço global experimental de 12288 × 6144 registra posições. O lote A–F ocupa aproximadamente 35,8% da tela de trabalho de 6489 × 3244 e conserva densidade nativa de aproximadamente 0,528 por eixo no espaço global. Os tamanhos definitivos dependem de revisão e teste. Veja o [pipeline de produção](MAP_PRODUCTION_PIPELINE.md).

## Decisões pendentes

| Tema | Em aberto |
|---|---|
| Dimensões da arte | Resolução definitiva e proporção total do mapa |
| Organização e carregamento | Divisão de texturas em tiles e carregamento dinâmico |
| Recursos | Formatos, compressão definitiva e viabilidade do orçamento por mapa |
| Serviços | Cloud Save e outros serviços externos |
| Distribuição Android | Package Android definitivo |
| Produto | Quantidade de expansões ou continentes, eventual revisão de três mapas por DLC, validação regional dos preços-alvo, economia de HINTs, idiomas definitivos, interface e menus |

As decisões pendentes dependem de estudos, prototipagem e aprovação.
