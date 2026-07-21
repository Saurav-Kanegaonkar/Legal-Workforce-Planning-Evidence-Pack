# Status

Status: complete.

The repository contains a reproducible data-backed analytics workbench for Legal workforce planning. It includes deterministic synthetic source data, generated analysis outputs, SQL checks, rendered evidence images, and executive recommendations.

## Reproduction

Run:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/build_legal_workforce_pack.py
```

## Evidence

Rendered evidence images are stored in `docs/images/` and embedded in `README.md`. Generated CSV outputs are stored in `analysis/outputs/`.
