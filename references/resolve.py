"""List applicable references and verify the files present on this executor."""

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path

library = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--mapa", help="ID do mapa, por exemplo london")
parser.add_argument("--etapa", help="Etapa registrada em consultar_em")
parser.add_argument("--id", action="append", dest="ids", help="ID exato, repetível")
parser.add_argument("--diagnosticos", action="store_true", help="Inclui estudos, exemplos negativos e links externos")
parser.add_argument("--privado", type=Path, default=Path(os.environ.get(
    "FYA_REFERENCIAS_PRIVADAS", "/workspace/FoundYouAll-referencias-privadas"
)))
args = parser.parse_args()
catalog = json.loads((library / "CATALOG.json").read_text(encoding="utf-8"))
entries = catalog["referencias"]
unknown = set(args.ids or []) - {item["id"] for item in entries}
if unknown:
    parser.error(f"IDs desconhecidos: {', '.join(sorted(unknown))}")

results = []
for item in entries:
    if args.ids and item["id"] not in args.ids:
        continue
    if args.mapa and item["aplicabilidade"] not in {"geral", args.mapa}:
        continue
    if args.etapa and args.etapa not in item["consultar_em"]:
        continue
    if not (args.ids or args.diagnosticos) and item["uso"] != "positivo":
        continue
    storage = item["armazenamento"]
    path = item["caminho"]
    evidence = None
    if path:
        root = args.privado if storage == "privado" else library.parent
        candidate = (root / path).resolve()
        if not candidate.is_file():
            status = "arquivo_ausente"
        elif item["sha256"] and sha256(candidate.read_bytes()).hexdigest() != item["sha256"]:
            status = "hash_divergente"
        else:
            status = "hash_verificado" if item["sha256"] else "documento_local"
            evidence = str(candidate)
    else:
        status = item["disponibilidade"]
    results.append({**item, "verificacao_atual": status, "arquivo_verificado": evidence})

print(json.dumps(results, ensure_ascii=False, indent=2))
