# Biblioteca de referências artísticas

O [catálogo oficial](CATALOG.json) identifica cada referência por ID, origem, finalidade, etapa, escopo, homologação e direitos. Os registros gerais valem para o produto. O [índice de Londres](maps/london/README.md) reúne as referências específicas do mapa. Imagens de produção e comparativos privados ficam em um acervo ao lado do checkout. Referências externas ficam no catálogo por link e finalidade de consulta.

## Uso antes de cada tarefa artística

1. **ChatGPT — Gerência.** Filtrar o catálogo pela etapa e pelo mapa. Selecionar as referências pertinentes e informar no briefing seus IDs, caminhos exatos e a característica que cada imagem orienta. Avaliar e homologar as entregas dentro das diretrizes e da delegação vigentes. Encaminhar mudanças estratégicas à Direção.
2. **Codex — Execução.** Resolver os caminhos e conferir os hashes. Abrir e examinar as imagens pertinentes antes de preparar ou gerar arte. Registrar separadamente os IDs consultados e os efetivamente usados na geração. Verificar acervo, pacotes privados e entregas históricas antes de comunicar uma ausência. Preservar os originais e catalogar as novas referências quando homologadas.
3. **Proprietário — Direção.** Apresentar referências novas quando pertinente, definir as diretrizes estratégicas e autorizar mudanças estratégicas, gastos, versionamento e publicação. O uso das referências existentes faz parte do fluxo normal da Gerência e da Execução.

O campo `uso` distingue padrões positivos, diagnóstico, histórico, exemplos negativos e consultas externas. Em uma geração, use os padrões positivos pertinentes ao objetivo e ao escopo de sua homologação. Reserve exemplos negativos para comparação e revisão. Disponibilidade registrada no catálogo descreve o último inventário. A execução deve verificar a disponibilidade na sessão atual.

## Localização e verificação

Na raiz do repositório, use Python 3 sem dependências adicionais.

```sh
python3 references/resolve.py --mapa london --etapa reconstrucao_regional
python3 references/resolve.py --id FYA-REF-NITIDEZ-EMBARCACAO
python3 references/resolve.py --mapa london --etapa validacao --diagnosticos
```

O acervo privado usa caminhos relativos registrados em `caminho`. A raiz padrão no Cloud é `/workspace/FoundYouAll-referencias-privadas`. Use `--privado DIRETORIO` ou `FYA_REFERENCIAS_PRIVADAS` para apontar a raiz em outro executor. Um resultado `hash_verificado` confirma que o arquivo físico corresponde ao catálogo. A inspeção visual do arquivo continua sendo uma etapa separada. Para caminhos ausentes ou divergentes, registre o ID e a causa antes de decidir se a produção depende do original.

## Continuidade privada

A entrega da FYA-04.2.4.1 inclui `FYA-04.2.4.1-Referencias-Privadas.zip`, dedicado às referências selecionadas. Preserve uma cópia em armazenamento gratuito sob controle da equipe, como um volume local privado ou um compartilhamento privado existente sem custos recorrentes. Em outro executor, extraia o pacote em uma raiz privada fora do checkout com acesso limitado à equipe e aponte o resolvedor para ela. O arquivo `SHA256SUMS.txt` permite conferir a extração inteira com `sha256sum -c --strict SHA256SUMS.txt`.

Caso o pacote ainda não esteja no executor, a Execução deve consultar primeiro o acervo compartilhado autorizado e as entregas privadas acessíveis. O catálogo permanece consultável no GitHub depois do versionamento autorizado. O acesso entre sessões aos binários depende da disponibilidade do acervo privado no executor. Links de download de chats e caminhos do Cloud podem deixar de funcionar quando um ambiente é substituído.
