# Map Production Pipeline — v0.1

Esta é a metodologia preliminar aprovada para continuar a produção. O resultado final depende da homologação artística pelo responsável e da validação de Cats in London em Android. Consulte [PROJECT_STATUS.md](PROJECT_STATUS.md) para recuperar a versão em produção.

## 1. Princípios e pontos de aprovação

Priorizar excelência artística, identidade original, consistência e qualidade acima da quantidade. Trabalhar em lotes pequenos, reaproveitar os recursos e procedimentos aprovados e evitar repetir ensaios sem mudança de hipótese. Registrar separadamente decisões aprovadas, hipóteses técnicas, propostas e medições. A direção aprova a composição integral, a continuidade e o acabamento da arte regional, cada animal no contexto, a coloração, os recursos sonoros e a experiência final no aparelho. A autorização de um lote só abrange seu escopo.

Antes de cada briefing artístico, a Gerência consulta a [biblioteca](../references/README.md), indica IDs, caminhos e atributos a usar e avalia a entrega conforme as diretrizes. A Execução localiza e verifica os arquivos, examina as imagens, registra quais foram consultadas e usadas e inclui novas referências homologadas no catálogo. A Direção autoriza mudanças estratégicas, gastos, versionamento e publicação. O [catálogo](../references/CATALOG.json) distingue padrões positivos, exemplos negativos e estudos para diagnóstico.

## 2. Definição do mapa

Escolher a cidade ou temática, uma única espécie por mapa e os marcos que expressem a cultura local. Usar arquitetura, ruas, comércio, vegetação e transporte para ligar os marcos à exploração. Elaborar uma composição integral em Line Art, com pontos plausíveis de descoberta em todos os planos. Em Cats in London, a composição expandida FYA-04.1.1 foi homologada. Elizabeth Tower, London Eye, o ônibus de dois andares e a Guarda Real fazem parte dessa identidade. A composição aprovada fixa as relações espaciais antes do recorte regional.

## 3. Direção artística

Adotar vista verdadeiramente frontal, horizontal, com fachadas em elevação e veículos predominantemente de lado. Mostrar profundidade por escala relativa, sobreposição e composição. Usar traços pretos finos, delicados e consistentes. Fundos e superfícies internas começam brancos. Sombras, gradientes, preenchimentos cinza e texturas tonais ficam fora da direção inicial. Preservar proporções naturais, continuidade visual, unidade de estilo e reconhecimento cultural. Detalhes distantes podem ser menores e precisam continuar legíveis.

A ampliação raster preservou a baixa definição da fonte, e filtros criaram halos. A vetorização automática integral perdeu ornamentos ou alterou pesos. A montagem de elementos gerados separadamente quebrou a unidade. Cortes em grades e cornijas exigiram mais correções que cortes por margens e passagens. Esses ensaios orientam a seleção dos novos recortes.

## 4. Reconstrução regional e integração

1. Partir da composição homologada. Escolher limites por passagens, paredes, silhuetas, bordas de vegetação ou água. Conservar pilar, fachada ou ornamento inteiro quando possível. Selecionar o lote com avanço útil e espaço compartilhado suficiente para comparar os traços.
2. Registrar o retângulo da fonte `[x0,y0,x1,y1)`, da origem no canto superior esquerdo, e o identificador da região. Projetar no espaço global com `xg = x × Wg / Wf` e `yg = y × Hg / Hf`. Guardar posição, extensão e escala de cada eixo, dimensões nativas, parâmetros, recortes, sobreposição, deslocamentos e máscaras.
3. Reconstruir regionalmente na resolução nativa adequada. Usar o recorte da composição, a referência de nitidez da embarcação e os limites adjacentes disponíveis. Preservar geometria, enquadramento, proporções e elementos nas bordas. Guardar PNGs nativos e parâmetros. A geração exige autorização da etapa.
4. Inspecionar a sobreposição na mesma escala. Preferir uma máscara binária perto de limites naturais, com o menor antialiasing suficiente para o corte. Aplicar correções locais de posição e contorno pelo encontro dos elementos. Em A+B, a FYA-04.2.2 reaproveitou pixels de A para restaurar o pilar. Os retoques do gradil e do passeio alteraram cerca de 0,79% dos pixels. Preservar os pixels aprovados fora da faixa autorizada. Na FYA-04.2.3, A+B foi copiada com igualdade de pixels.
5. Registrar as prioridades, os caminhos dos cortes, o alfa das áreas pendentes e a fração da união. Para medir cobertura, dividir os pixels de alfa válido pelo total da tela de trabalho. Sobreposições contam uma vez. Na FYA-04.2.3, a união de A–F cobre **35,8%**. As bordas pendentes permanecem transparentes na integração.
6. Comparar antes e depois, também no mapa. Ganho real de definição, proporções preservadas, detalhes legíveis e continuidade discreta permitem recomendar reaproveitamento. Cortes evidentes, duplicações, perda de detalhe ou mudanças substanciais de geometria exigem correção ou rejeição pela direção. Quando uma região ficar isolada, registrar seus limites e pendências. Pedir aprovação antes de iniciar o próximo lote.

A referência homologada é **1774 × 887 px nativos**. A–F usam recortes de **1536 × 1024 px nativos** e A+B corrigida tem **2330 × 1024 px**. A tela da integração parcial é **6489 × 3244 px**. C e D variam um pixel na largura pela colocação arredondada. **12288 × 6144 px** é o sistema global experimental, com densidade disponível de aproximadamente **0,528 px nativo por px global** em cada eixo no lote. A interpolação usada para posicionamento ou exibição é registrada à parte da definição reconstruída. A dimensão final permanece em aberto.

Mosaicos servem à produção artística. Áreas de coloração, trajetórias, posições de animais e câmera usam coordenadas do mapa e permanecem independentes das divisões regionais. Os comandos testados e dependências estão em [tools/map_production/README.md](../tools/map_production/README.md).

## 5. Validação de nitidez

Usar tela horizontal de **1280 × 720**. Em 1×, enquadrar o mapa inteiro sem distorção. A escala é `min(largura da tela / largura global, altura da tela / altura global) × zoom`. Comparar 1×, 2×, 3,5× e 4× com os mesmos centros, recortes e escalas nos pares. Limitar o centro às bordas. Comparar primeiro plano, plano intermediário e plano distante, especialmente a 4×, mantendo o tamanho natural dos elementos. Verificar contornos, linhas próximas, ornamentos e emendas. Em pranchas contextuais, indicar quais áreas exibem a fonte pendente. A nitidez deve permanecer satisfatória em todo o mapa. As simulações são estáticas. O máximo definitivo de zoom e a dificuldade exigem teste no APK instalado em Android.

## 6. Animais e esconderijos

Cada mapa padrão tem **exatamente 50 animais de uma espécie**. Planejar os locais individualmente, com escala, apoio físico, gravidade e oclusão plausíveis. Variar expressão, pose e orientação conforme o esconderijo e usar anatomia estilizada coerente. O animal precisa ser reconhecível na parte visível. A dificuldade vem de camuflagem e observação. Em suportes móveis, manter a posição relativa e garantir oportunidades recorrentes de descoberta. Usar IDs permanentes de 01 a 50 e apresentar imagens no contexto para aprovação de cada animal. A biblioteca extensa de poses prévias foi abandonada.

## 7. Coloração orgânica

O cenário inicia em preto e branco. A descoberta colore o animal individualmente, e a conclusão de uma área colore seus elementos seguindo a arquitetura e a composição. Ao encontrar todos os animais, o cenário fica totalmente colorido. Usar transições suaves e preservar os contornos. As áreas orgânicas são independentes dos mosaicos. Um objeto móvel tem área lógica própria e o gato encontrado permanece colorido quando acompanha o objeto. Máscaras, shaders, formatos e integração com a Godot dependem de implementação e teste.

## 8. Cidade viva

Prever pedestres, carros, táxis, ônibus, embarcações, balões e a London Eye. Os movimentos são suaves, recorrentes e sem penalidade. As cabines acompanham a rotação da London Eye mantendo a orientação natural. Animais podem acompanhar suportes móveis. Planejar fundos completos ou reconstruíveis atrás dos elementos em movimento. Trajetórias cruzam divisões regionais e devem permitir descoberta confortável. A implementação permanece pendente.

## 9. Identidade sonora

Cada cidade terá trilha instrumental suave e relaxante, contínua e com transições imperceptíveis. Cats in London terá influência britânica discreta, piano suave, cordas delicadas, referência de 60–80 BPM e ausência de vocais. Mapas de gatos usarão cinco a oito miados discretos e fofos. A descoberta combina miado, efeito delicado e feedback “Found you!”. A conclusão de área tem feedback sonoro especial, e a descoberta de todos os animais tem celebração audiovisual própria. Música e efeitos têm controles independentes. A reprodução funciona offline, com sons não punitivos e recursos originais ou licenciados para uso comercial, sem custos recorrentes. A produção e homologação dos áudios estão pendentes.

## 10. Empacotamento e homologação

Cada mapa tem pacote independente, com arte e áudio próprios e motor de jogo compartilhado. A referência é **20 MB por mapa**, com limite aprovado de **30 MB** para o conteúdo entregue. Medir separadamente tamanho de download, espaço instalado e memória. A meta é **60 FPS**, com referência mínima de estabilidade de **30 FPS**. Essas metas exigem medição real. Verificar nitidez, zoom, dificuldade, carregamento, memória, desempenho e funcionamento offline em APK instalado em Android. Os limites de distribuição não se aplicam aos originais e backups privados. Veja [Decisões técnicas](TECHNICAL_DECISIONS.md#distribuição-interface-e-homologação).
