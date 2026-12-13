from pathlib import Path

from extract import extract
from schema import JobOffer

TEXT_FIELDS = ["company", "role", "location", "contract_type", "start_date", "duration"]
LIST_FIELDS = ["required_skills", "preferred_skills"]


def norm(value):
    return None if value is None else value.strip().lower()


files = sorted(Path("data/dev").glob("*.txt"))
if not files:
    raise SystemExit("Aucune offre dans data/dev")

correct = {field: 0 for field in TEXT_FIELDS}
counts = {field: {"found": 0, "predicted": 0, "expected": 0} for field in LIST_FIELDS}

for txt in files:
    gold = JobOffer.model_validate_json(txt.with_suffix(".json").read_text(encoding="utf-8"))
    print(f"\n--- {txt.name}")
    try:
        pred = extract(txt.read_text(encoding="utf-8"))
    except ValueError as error:  # réponse du modèle invalide : compte comme un échec
        print("Échec :", error)
        for field in LIST_FIELDS:
            counts[field]["expected"] += len({norm(s) for s in getattr(gold, field)})
        continue

    for field in TEXT_FIELDS:
        expected, got = norm(getattr(gold, field)), norm(getattr(pred, field))
        if expected == got:
            correct[field] += 1
        else:
            print(f"{field} : attendu {expected!r}, obtenu {got!r}")

    for field in LIST_FIELDS:
        expected = {norm(s) for s in getattr(gold, field)}
        got = {norm(s) for s in getattr(pred, field)}
        counts[field]["found"] += len(expected & got)
        counts[field]["predicted"] += len(got)
        counts[field]["expected"] += len(expected)
        if expected != got:
            print(f"{field} : manquées {expected - got}, en trop {got - expected}")

print(f"\n=== Résultats sur {len(files)} offres")
for field in TEXT_FIELDS:
    print(f"{field:18} exactitude {correct[field] / len(files):.0%}")

for field, c in counts.items():
    precision = c["found"] / c["predicted"] if c["predicted"] else 0
    recall = c["found"] / c["expected"] if c["expected"] else 0
    print(f"{field:18} précision {precision:.0%}, rappel {recall:.0%}")