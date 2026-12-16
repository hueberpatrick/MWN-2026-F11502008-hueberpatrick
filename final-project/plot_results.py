import csv
from pathlib import Path
from statistics import mean, stdev
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
(root / "figures").mkdir(exist_ok=True)

with open(root / "results" / "summary.csv") as f:
    rows = list(csv.DictReader(f))

metrics = [
    ("ADT_ms", "Average Delay Time [ms]", "adt"),
    ("Jitter_ms", "Mean Jitter [ms]", "jitter"),
    ("PDR_percent", "Packet Delivery Ratio [%]", "pdr")
]

for metric, ylabel, filename in metrics:
    plt.figure(figsize=(8, 5))

    for mode in ["Periodic", "Poisson"]:
        x, y, error = [], [], []

        for ue in range(1, 7):
            values = [
                float(r[metric]) for r in rows
                if int(r["UE"]) == ue
                and r["Traffic"] == mode
            ]

            if values:
                x.append(ue)
                y.append(mean(values))
                error.append(
                    stdev(values) if len(values) > 1 else 0
                )

        plt.errorbar(
            x, y, yerr=error,
            marker="o", capsize=4, label=mode
        )

    plt.xlabel("Number of UEs")
    plt.ylabel(ylabel)
    plt.xticks(range(1, 7))
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(root / "figures" / f"{filename}.png", dpi=200)
    plt.close()

print("SUCCESS: Three figures created")
