from pathlib import Path

from pydantic import ValidationError

from schema import JobOffer

files = sorted(Path("data/dev").glob("*.json"))
errors = 0

for path in files:
    try:
        JobOffer.model_validate_json(path.read_text(encoding="utf-8"))
        print(f"OK      {path.name}")
    except ValidationError as error:
        errors += 1
        print(f"ERREUR  {path.name}")
        print(error)

print(f"\n{len(files)} fichiers, {errors} en erreur")