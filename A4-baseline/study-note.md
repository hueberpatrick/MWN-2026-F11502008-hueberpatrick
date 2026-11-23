# A4 – Simplified Baseline Reproduction

## 1. Objective

This project investigates the average packet delivery time (ADT) in terrestrial and satellite-terrestrial 5G networks using ns-3 and 5G-LENA.

The objective is to reproduce the qualitative behavior presented in Figure 4 of the selected IEEE paper.

## 2. Reference Paper

N. Badini, M. Marchese, and F. Patrone,
"NS-3-based 5G Satellite-Terrestrial Integrated Network Simulator,"
IEEE MELECON, 2022.

DOI: https://doi.org/10.1109/MELECON53508.2022.9843098

Additional sources: [Paper Links](references/paperlinks.md)

## 3. Simulation Environment

- Ubuntu 24.04
- ns-3 version 3.46
- 5G-LENA version 4.1.1
- C++
- GitHub Codespaces

## 4. Simulation Setup

Two scenarios were implemented:

1. Terrestrial 5G network
2. Simplified satellite-terrestrial 5G network

| Parameter | Value |
|---|---|
| Number of UEs | 1–6 |
| Number of gNBs | 2 |
| UDP payload | 1280 bytes |
| Simulation duration | 2 seconds |
| Handover time | 1.2 seconds |
| Traffic types | Low-latency and voice |
| Packets per UE | 160 |
| Additional satellite delay | Approximately 4 ms |

The satellite scenario approximates satellite propagation using an additional fixed backhaul delay.

A handover between the two gNBs is performed during the simulation.

## 5. Results

Average Delivery Time (ADT) was calculated using packet-weighted FlowMonitor measurements.

| UEs | Terrestrial ADT (ms) | Satellite ADT (ms) |
|---|---:|---:|
| 1 | 0.347261 | 4.345699 |
| 2 | 0.524801 | 4.524229 |
| 3 | 0.493914 | 4.492360 |
| 4 | 0.661925 | 4.663781 |
| 5 | 0.547904 | 4.548245 |
| 6 | 0.831457 | 4.830424 |

### Reproduced Figure

![Simplified Figure 4 Reproduction](results/figure4-reproduction.png)

### Original Reference Figure

![Original Figure 4](references/reference_chart.png)

The satellite scenario consistently shows higher average delivery times than the terrestrial scenario.

The difference is approximately 4 ms across all tested UE counts.

## 6. Source Files

- `src/a4-terrestrial.cc` – Terrestrial simulation
- `src/a4-satellite.cc` – Simplified satellite simulation
- `results/A4_Figure4_results.csv` – Simulation results
- `results/figure4-reproduction.png` – Generated results plot

## 7. Reproduction Instructions

Copy both simulation source files into the ns-3 `scratch` directory.

From the ns-3 root directory, execute:

    for n in 1 2 3 4 5 6; do
      /usr/bin/python3 ./ns3 run "scratch/a4-terrestrial --ueCount=$n"
      /usr/bin/python3 ./ns3 run "scratch/a4-satellite --ueCount=$n"
    done

The resulting ADT measurements can be compared with the provided CSV file.

## 8. Limitations

This project is a simplified baseline reproduction rather than an exact implementation of the original paper.

The satellite scenario uses a fixed additional propagation delay.

Detailed satellite radio propagation, orbital movement, and satellite network dynamics are not modeled.

Consequently, the results demonstrate the effect of additional propagation delay but do not constitute an exact numerical reproduction of the original research.

## 9. Conclusion

The simulations demonstrate that additional satellite propagation delay increases the average packet delivery time compared with terrestrial 5G communication.

The project establishes a reproducible baseline for investigating latency differences between terrestrial and simplified satellite-terrestrial 5G networks.
