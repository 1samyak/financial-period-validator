"""Detect overlapping comparable filing periods and missing matching comparison blocks."""

import argparse
import json
import sys
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from collections import defaultdict, Counter
from bisect import bisect_right
import re

def number(value):
    if isinstance(value, bool) or value is None:
        raise ValueError("expected finite number")
    try:
        n = Decimal(str(value))
    except (InvalidOperation, TypeError):
        raise ValueError(f"invalid number: {value!r}") from None
    if not n.is_finite():
        raise ValueError("non-finite number")
    return n

def positive(value):
    x = number(value)
    if x <= 0:
        raise ValueError("expected positive number")
    return x

def stamp(value):
    try:
        t = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (ValueError, AttributeError):
        raise ValueError(f"invalid timestamp: {value!r}") from None
    if t.tzinfo is None or t.utcoffset() is None:
        raise ValueError("timestamps must include a UTC offset")
    return t.astimezone(timezone.utc)

def day(value):
    return date.fromisoformat(value)

def fmt(value):
    return format(value, "f")


def audit(data):
    groups=defaultdict(list)
    periods=data["periods"]
    issues=[]
    tolerance=data.get("tolerance_days",7)
    if isinstance(tolerance,bool) or not isinstance(tolerance,int) or tolerance<0:
        raise ValueError("tolerance_days must be a nonnegative integer")
    parsed=[]
    for i,r in enumerate(periods):
        key=tuple(r[k] for k in ("company","scope","kind"))
        if not all(isinstance(x,str) and x.strip() for x in key):
            raise ValueError("blank comparison key")
        start,end=day(r["start"]),day(r["end"])
        if end<start: raise ValueError("end before start")
        groups[key].append((start,end,i))
        parsed.append((key,start,end))
    for group in groups.values():
        group.sort()
        active=[]
        for start,end,i in group:
            active=[item for item in active if item[0]>=start]
            for oldend,j in active:
                issues.append({"type":"overlapping_periods","rows":[j,i]})
            active.append((end,i))
    for pair in data.get("comparison_pairs",[]):
        if len(pair)!=2 or any(type(x)!=int or x<0 or x>=len(parsed) for x in pair):
            raise ValueError("invalid comparison pair")
        i,j=pair
        a,sa,ea=parsed[i]; b,sb,eb=parsed[j]
        if a!=b:
            issues.append({"type":"comparison_key_mismatch","rows":[i,j]})
        if abs((ea-sa).days-(eb-sb).days)>tolerance:
            issues.append({"type":"duration_mismatch","rows":[i,j]})
    return {"period_count":len(parsed),"issues":issues}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", help="JSON input file or - for stdin")
    args = p.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin)
        else:
            with open(args.input, encoding="utf-8") as source:
                data = json.load(source)
        result = audit(data)
        print(json.dumps(result, indent=2, sort_keys=True))
        return int(bool(result.get("issues")))
    except (ValueError, TypeError, KeyError, InvalidOperation, OSError, OverflowError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
