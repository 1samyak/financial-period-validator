# financial-period-validator

Detect overlapping comparable filing periods and missing matching comparison blocks.

## Why use it

Input inclusive start and end dates with company, scope, and kind. Overlap checks apply within a company/scope/kind (e.g. quarter vs quarter, not quarter vs fiscal-year). Optionally supply comparison pairs as zero-based row indices: scope, company, kind must match; duration tolerance_days defaults to seven days for non-calendar fiscal periods. No assumptions about fiscal year-end or exact accounting standards. Separate revisions before auditing.

## Run

Python 3.11+; no dependencies or network access. Clone this repository, then run:

```bash
python financial_period_validator.py example.json
python -m unittest discover -v
```

Input is a JSON object with the fields in `example.json`. Use `-` for stdin.
Results are JSON; decimal monetary results are emitted as exact decimal strings.
Exit status: 0 no findings, 1 audit findings (inspect the `issues` array), 2 invalid input.
Import `audit(data)` for the same functionality as the CLI.

Synthetic input only; use authorized sources and verify conventions against the vendor or issuer.
This tool does not supply market data, make trades, or provide investment advice. No warranty.

## License
MIT.
