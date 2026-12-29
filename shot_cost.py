import csv
import sys
from decimal import Decimal

charges = {}
covered = set()
with open(sys.argv[1], newline="", encoding="utf-8-sig") as source:
    rows = csv.DictReader(source, strict=True)
    if sorted(rows.fieldnames or []) != ["charge_id", "shot_id", "usable", "usd"]:
        raise ValueError("Expected charge_id, shot_id, usd and usable exactly once each")
    for row in rows:
        if None in row or None in row.values():
            raise ValueError(f"Expected four cells on CSV line {rows.line_num}")
        key = row["charge_id"].strip()
        shot = row["shot_id"].strip()
        cost = Decimal(row["usd"])
        flag = row["usable"].strip()
        if not key or not shot or flag not in {"0", "1"} or not cost.is_finite() or cost < 0:
            raise ValueError("Check charge ID, shot ID, cost and review flag")
        entry = (shot, cost, flag)
        if charges.setdefault(key, entry) != entry:
            raise ValueError(f"Conflicting rows for charge {key}")
        if flag == "1":
            covered.add(shot)

total = sum((entry[1] for entry in charges.values()), Decimal(0))
print(f"Charges {len(charges)} | Spend ${total} | Shots covered {len(covered)}")
print(f"${total / len(covered):.4f} per usable shot" if covered else "No usable shots")
