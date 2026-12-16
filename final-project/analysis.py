import re
import csv
from pathlib import Path
from statistics import mean, stdev

root = Path(__file__).resolve().parent
rows = []

for f in sorted((root / "results").glob("ue*_mode*_seed*")):
    m = re.fullmatch(r"ue(\d+)_mode(\d+)_seed(\d+)", f.name)
    if not m:
        continue

    text = f.read_text()

    tx = list(map(int, re.findall(r"Tx Packets:\s+(\d+)", text)))
    rx = list(map(int, re.findall(r"Rx Packets:\s+(\d+)", text)))
    delay = re.findall(r"Mean flow delay:\s+([\d.]+)", text)
    jitter = list(map(float, re.findall(r"Mean jitter:\s+([\d.]+)", text)))

    if not tx or not delay or len(tx) != len(rx) or len(rx) != len(jitter):
        continue

    pairs = sum(max(n-1, 0) for n in rx)

    rows.append({
        "UE": int(m[1]),
        "Traffic": "Poisson" if m[2] == "1" else "Periodic",
        "Run": int(m[3]),
        "Tx": sum(tx),
        "Rx": sum(rx),
        "ADT_ms": float(delay[0]),
        "Jitter_ms": sum(j*n for j,n in zip(jitter,rx))/pairs if pairs else 0,
        "PDR_percent": 100*sum(rx)/sum(tx)
    })

if not rows:
    print("No completed simulations yet.")
    exit()

with open(root / "results" / "summary.csv", "w") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Completed simulations: {len(rows)} / 120")

for ue in range(1, 7):
    for mode in ["Periodic", "Poisson"]:
        group = [r for r in rows if r["UE"] == ue and r["Traffic"] == mode]
        if not group:
            continue
        adt = [r["ADT_ms"] for r in group]
        sd = stdev(adt) if len(adt)>1 else float("nan")
        print(f"UE={ue} {mode:8} n={len(group):2} "
              f"ADT={mean(adt):.4f} ms "
              f"SD={sd:.4f} "
              f"Jitter={mean(r['Jitter_ms'] for r in group):.4f} ms "
              f"PDR={mean(r['PDR_percent'] for r in group):.4f}%")
