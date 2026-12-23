# Financial Period Validator

Before calculating growth, make sure the periods being compared describe the same kind of result. A quarter versus a half-year or standalone versus consolidated filing isn't a like-for-like comparison.

```bash
python financial_period_validator.py example.json
```

The [fixture](example.json) compares two consolidated quarters for one synthetic company, January through March in consecutive years. It reports `period_count: 2` and no issues.

### How to feed it

Each period needs `company`, `scope`, `kind`, and inclusive ISO start/end dates. Overlap checks stay within the same company, scope and kind, so the annual filing is not automatically compared to its component quarters.

Optionally supply `comparison_pairs` as zero-based row-index pairs. It then checks both the comparison key and period length. The default `tolerance_days` is 7, configurable for non-calendar fiscal periods.

It doesn't decide whether two filing versions are equivalent, infer a fiscal calendar or fill missing quarters. Separate revisions and define appropriate period kinds before running the check.

Run locally on Python 3.11+; import `audit(data)` or read JSON from stdin with `-`. Exit 0 means no detected issues, 1 means a comparison or overlap needs attention, 2 means invalid input.

```bash
python -m unittest discover -v
```

MIT license; sample dates are synthetic.
