#!/usr/bin/env python3
"""Check the arithmetic of every demo invoice (prior and new) and report where it is wrong.

Every invoice must be internally consistent except where a case plants an error. Run from
anywhere: python3 demo/inputs/check_arithmetic.py. Exit 1 if the set of inconsistent invoices
differs from the planted list below.
"""
from __future__ import annotations

import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLANTED = {  # file stem -> what is wrong on purpose
    "INV-HOS-2026-0109": "line 1 total is 597.00, not 3 x 189.00 = 567.00 (MATH)",
    "INV-HOS-2026-0110": "total due 560.88, not 422.40 + 84.48 = 506.88 (TOTAL)",
    "INV-HOS-2026-0117": "line 1 total is 130.00, not 10 x 12.00 = 120.00 (MATH); VAT on exempt line 1 (TAX)",
    "INV-HOS-2026-0113": "VAT charged on the exempt handbook (TAX)",
}
EXEMPT = ("Staff training handbook (printed)", "Fire safety training booklet (printed)")
D = lambda x: Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def check(text: str) -> list[str]:
    problems, subtotal, taxable = [], Decimal(0), Decimal(0)
    for m in re.finditer(r"^\| (\d+) \| (.+?) \| (-?\d+) \| ([\d.]+) \| (\S+) \| (-?[\d.]+) \|$", text, re.M):
        n, desc, qty, unit, vat, lt = m.groups()
        expected = D(Decimal(qty) * Decimal(unit))
        if expected != Decimal(lt):
            problems.append(f"line {n}: {qty} x {unit} = {expected}, invoice says {lt}")
        if desc in EXEMPT and vat != "exempt":
            problems.append(f"line {n}: VAT '{vat}' on exempt item {desc}")
        if desc not in EXEMPT and vat != "20%":
            problems.append(f"line {n}: VAT '{vat}' on taxable item {desc}")
        subtotal += Decimal(lt)
        if vat == "20%":
            taxable += Decimal(lt)
    sub = Decimal(re.search(r"^Subtotal: (-?[\d.]+)$", text, re.M).group(1))
    vat_amt = Decimal(re.search(r"^VAT: (-?[\d.]+)$", text, re.M).group(1))
    total = Decimal(re.search(r"^Total due: (-?[\d.]+)$", text, re.M).group(1))
    if sub != subtotal:
        problems.append(f"subtotal {sub} != sum of lines {subtotal}")
    if vat_amt != D(taxable * Decimal("0.2")):
        problems.append(f"VAT {vat_amt} != 20% of taxable lines {D(taxable * Decimal('0.2'))}")
    if total != D(sub + vat_amt):
        problems.append(f"total {total} != subtotal + VAT {D(sub + vat_amt)}")
    return problems


def main() -> int:
    docs = {}
    priors = (HERE.parent / "invoice-skill" / "reference" / "prior-invoices.md").read_text(encoding="utf-8")
    for block in priors.split("\n---\n"):
        m = re.search(r"^# Invoice (\S+)", block, re.M)
        if m:
            docs[f"prior {m.group(1)}"] = block
    for p in sorted((HERE / "new").glob("*.md")):
        docs[p.stem] = p.read_text(encoding="utf-8")
    bad = {}
    for name, text in docs.items():
        problems = check(text)
        status = "planted" if name in PLANTED else ("INCONSISTENT" if problems else "ok")
        print(f"{name}: {status}" + ("; ".join([""] + problems) if problems else ""))
        if problems:
            bad[name] = problems
    unexpected = sorted(set(bad) - set(PLANTED))
    missing = sorted(set(PLANTED) - set(bad))
    if unexpected or missing:
        print(f"\nFAIL: unexpected inconsistencies {unexpected}; planted errors not found {missing}")
        return 1
    print(f"\nOK: {len(docs)} invoices checked; the only inconsistencies are the {len(PLANTED)} planted ones.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
