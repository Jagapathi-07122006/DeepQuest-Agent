# DeepQuest Agent

A deterministic research planning and evidence organization prototype for user-provided source notes.

## Features
- Validate a research question and source records.
- Generate investigation subquestions.
- Retrieve candidate sentences using question-term overlap.
- Preserve source IDs for traceability.
- Report evidence gaps when no candidate sentence matches.

## Example input
```json
{
  "question": "What factors influence urban air quality?",
  "sources": [
    {
      "id": "notes-01",
      "notes": "Traffic emissions contribute to urban air pollution. Green spaces can affect local environmental conditions."
    }
  ]
}
```

## Run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m deepquest.cli examples/research.json
```

## Scope
This prototype organizes supplied notes only. It does not browse, verify sources, or prove that a sentence supports a claim.
