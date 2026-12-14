# Ferramentas de produção regional de Cats in London

Estas ferramentas reproduzem a montagem e as pranchas a partir dos PNGs nativos preservados no checkpoint. A reconstrução artística foi feita nas etapas autorizadas. Os scripts operam localmente e usam as regiões existentes.

## Dependências

O ambiente de referência usa Python 3.12.14 e as versões registradas em `requirements.txt`. As pranchas usam DejaVu Sans Regular e Bold. Passe `--fontes DIRETÓRIO` em plataformas com outro caminho. Use a pasta `privado` do checkpoint como entrada e um diretório novo como saída.

## Comandos

A partir da raiz do checkout restaurado, com a pasta `privado` ao lado:

```sh
REC=../privado
SAIDA=../reproducao
mkdir -p "$SAIDA"

python tools/map_production/encaixar_ab.py "$REC" "$SAIDA/ab" \
  --plano "$REC/parametros/plano_ab.json"
python tools/map_production/pranchas_ab.py "$REC" "$SAIDA/ab-pranchas" \
  --plano "$REC/parametros/plano_ab.json"

python tools/map_production/reproduzir_correcao.py \
  "$REC/FYA-04.2.1" "$SAIDA/01_Integracao_Corrigida.png"
python tools/map_production/pranchas_correcao.py "$REC" "$SAIDA/correcao-pranchas"

python tools/map_production/reproduzir_lote.py "$REC" "$SAIDA/lote"
```

| Script | Entradas em `privado/` | Saídas |
| --- | --- | --- |
| `encaixar_ab.py` | Composição FYA-04.1.1, PNGs A/B, `parametros/plano_ab.json` | Integração A+B anterior ao acabamento, JSON e percurso `path.npy` |
| `pranchas_ab.py` | Composição, plano, JSON e integração FYA-04.2.1 | Planejamento, comparação de zoom e detalhe da emenda |
| `reproduzir_correcao.py` | Região A, integração e JSON da FYA-04.2.1 | PNG A+B corrigido, com máscaras e retoques definidos no script |
| `pranchas_correcao.py` | Composição, integrações FYA-04.2.1 e FYA-04.2.2, JSON atualizado | Antes e depois, detalhe, simulações de zoom |
| `reproduzir_lote.py` | Composição, A+B corrigida, JSON da FYA-04.2.2, PNGs C–F | Integração parcial, planejamento, zoom global, comparação entre planos e JSON do lote |

Em novos lotes, confirme os recortes, polilinhas, densidades e máscaras antes de adaptar os parâmetros específicos de cada etapa. Trabalhe em uma cópia dos recursos. Os scripts originais e os recortes de entrada preservados constam do manifesto privado. Veja [estado atual](../../docs/PROJECT_STATUS.md) e [pipeline](../../docs/MAP_PRODUCTION_PIPELINE.md).
