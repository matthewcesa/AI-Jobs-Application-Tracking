import ollama
import sys
from pathlib import Path
from schema import JobOffer

MODEL = "qwen2.5:7b"

PROMPT = """You extract facts from a job offer written in French or English.
Rules:
- Use only what is written. Never guess. Missing value: null or [].
- Copy values as written, do not translate (except contract_type).
- role: without "Stage", "Intern" or "(H/F)".
- duration: length of the contract, not weekly hours.
- Skills: short technical names, one per item.
- Exclude soft skills, spoken languages and degrees.
- "Java or Python": list both.
- Technologies mentioned but not asked for: do not list them.
- required_skills: asked for. preferred_skills: a plus or nice to have.
- If a value is not stated, output JSON null. Never write "not specified" or "non spécifié"."""


def extract(text: str) -> JobOffer:
    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": text},
        ],
        format=JobOffer.model_json_schema(),
        options={"temperature": 0, "num_ctx": 8192},
    )
    return JobOffer.model_validate_json(response.message.content)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage : python extract.py data/dev/offre01.txt")
    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    print(extract(text).model_dump_json(indent=2))