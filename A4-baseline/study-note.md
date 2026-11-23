# A4 — Baseline Reproduction
## Average Delivery Time in a Simplified 5G Satellite-Terrestrial Network

## 1. Overview

This assignment investigates the **Average Delivery Time (ADT)** in terrestrial and satellite-terrestrial 5G networks using ns-3 and the 5G-LENA NR module.

The work is based on the following publication:

**Reference:** N. Badini, M. Marchese, and F. Patrone, "NS-3-based 5G Satellite-Terrestrial Integrated Network Simulator," *2022 IEEE 21st Mediterranean Electrotechnical Conference (MELECON)*, 2022, doi: 10.1109/MELECON53508.2022.9843098.

**Target:** Figure 4 — Packet Average Delivery Time versus number of User Equipments (UEs).

The objective is to reproduce the qualitative difference between terrestrial and satellite-terrestrial communication and investigate the influence of propagation delay.

The reproduction uses a simplified satellite model. It does not reproduce the complete satellite communication architecture of the original paper.

### Research Questions

1. How does the number of UEs affect the average packet delivery time?
2. How does additional satellite propagation delay influence ADT?
3. Does the implemented simulation reproduce the expected qualitative behavior?
4. Which aspects of the original paper cannot be reproduced using the simplified model?

---

## 2. Background and Theoretical Model

### 2.1 Terrestrial and Satellite-Terrestrial Communication

In a terrestrial 5G network, UEs communicate through terrestrial gNBs connected to the core network.

In a satellite-terrestrial integrated network, part of the communication path may involve a satellite link.

Satellite communication introduces additional propagation delay because electromagnetic signals travel over substantially longer distances.

The propagation delay is approximated by:

$$
t_{\mathrm{prop}}=\frac{d}{v}
$$

where:

- $d$: propagation distance in meters
- $v$: propagation velocity in meters per second

For an idealized free-space propagation path:

$$
v\approx c=3\times10^8\ \mathrm{m/s}
$$

Assuming two 600 km propagation segments:

$$
d=2\times600\,000=1\,200\,000\ \mathrm{m}
$$

Therefore:

$$
t_{\mathrm{prop}}=\frac{1\,200\,000}{3\times10^8}
$$

$$
\boxed{t_{\mathrm{prop}}\approx4.0\ \mathrm{ms}}
$$

This calculation is the basis for the additional propagation delay used in the simplified satellite scenario.

**Important limitation:** The assumed 1,200 km path is an idealized model. Actual satellite propagation distances depend on satellite altitude, elevation angle, network topology, and routing.

### 2.2 End-to-End Delay

The total packet delivery time can be decomposed into:

$$
D_{\mathrm{E2E}}=
D_{\mathrm{prop}}+
D_{\mathrm{tx}}+
D_{\mathrm{queue}}+
D_{\mathrm{proc}}
$$

where:

| Component | Description |
|---|---|
| Propagation delay | Time required for signal propagation |
| Transmission delay | Time required to transmit packet bits |
| Queueing delay | Waiting time in network buffers |
| Processing delay | Time required for packet processing |

Transmission delay can be approximated by:

$$
D_{\mathrm{tx}}=\frac{L}{R}
$$

where $L$ is the packet length in bits and $R$ is the transmission rate in bit/s.

The simulation measures the combined packet delivery time rather than separately measuring every delay component.

### 2.3 Average Delivery Time

For $N_{\mathrm{rx}}$ successfully received packets:

$$
\boxed{
ADT=\frac{1}{N_{\mathrm{rx}}}
\sum_{i=1}^{N_{\mathrm{rx}}}
\left(t_{\mathrm{rx},i}-t_{\mathrm{tx},i}\right)
}
$$

where:

- $N_{\mathrm{rx}}$: number of successfully received packets
- $t_{\mathrm{tx},i}$: transmission timestamp
- $t_{\mathrm{rx},i}$: reception timestamp

The measurement represents the mean one-way delivery time of successfully received packets.

It is not equivalent to round-trip time (RTT).

---

## 3. Reference Paper and Experimental Objective

### 3.1 Original Research

The reference paper presents an ns-3-based simulation approach for integrated satellite-terrestrial 5G networks.

Figure 4 examines packet Average Delivery Time as a function of the number of UEs.

The figure provides the reference for evaluating how the communication architecture influences packet latency.

### 3.2 Original Figure

![Original Figure 4](references/reference_chart.png)

**Observation:** The figure allows a comparison of delivery-time behavior under different network conditions.

**Reproduction goal:** Implement comparable terrestrial and simplified satellite scenarios and investigate the resulting ADT.

The original paper's full system architecture and detailed experimental conditions are not reproduced in this assignment.

Consequently, the comparison focuses primarily on qualitative behavior and the effect of additional propagation delay.

---

## 4. Simulation Environment

| Component | Version / Configuration |
|---|---|
| Operating system | Ubuntu 24.04 |
| Network simulator | ns-3.46 |
| 5G NR extension | 5G-LENA 4.1.1 |
| Programming language | C++ |
| Development environment | GitHub Codespaces |
| Measurement | ns-3 FlowMonitor |
| Data analysis | CSV and Python/Matplotlib |

Two separate simulation programs were implemented:

- `src/a4-terrestrial.cc`
- `src/a4-satellite.cc`

An additional development version is retained in:

- `src/a4-baseline-handover-working.cc`

---

## 5. Simulation Scenario and Parameters

### 5.1 Network Topology

Both scenarios use:

- Two gNBs
- A variable number of UEs
- A packet-based UDP traffic model
- A handover between gNBs
- FlowMonitor measurements

The number of UEs is varied from 1 to 6.

**Terrestrial scenario**

```text
        Terrestrial 5G Network

              Core Network
                   |
               Backhaul
                   |
             +-----+-----+
             |           |
           gNB 1       gNB 2
             |           |
             +---- UEs --+
                  |
           Handover between
              the gNBs
```

**Simplified satellite scenario**

```text
       Simplified Satellite Scenario

              Core Network
                   |
          Additional fixed delay
              (~4.0 ms)
                   |
             +-----+-----+
             |           |
           gNB 1       gNB 2
             |           |
             +---- UEs --+
                  |
           Handover between
              the gNBs
```

The additional delay represents an idealized satellite propagation contribution.

It does not represent an explicitly simulated satellite radio channel.

### 5.2 Simulation Parameters

| Parameter | Value |
|---|---|
| Number of gNBs | 2 |
| Number of UEs | 1–6 |
| Traffic protocol | UDP |
| UDP application payload | 1280 bytes |
| Simulation duration | 2 s |
| Handover trigger time | 1.2 s |
| Traffic categories | Low-latency and voice |
| Packets per UE | 160 |
| Additional satellite delay | Approximately 4.0 ms |
| Primary performance metric | Average Delivery Time |

### 5.3 UE Distribution and Mobility

The simulation uses multiple UEs associated with the gNB network.

A handover is initiated during the simulation.

The serving gNB is determined dynamically, and the other gNB is selected as the handover target.

**Parameters requiring source-code verification:**

- Exact UE coordinates and spatial distribution
- gNB coordinates and inter-site distance
- Installed ns-3 MobilityModel
- UE velocity or static positioning
- Whether handover is triggered by movement or explicitly scheduled

These settings must be read directly from the C++ source files before claiming a specific mobility model.

### 5.4 Traffic Model

UDP traffic is generated for the UEs.

The application payload is 1280 bytes.

Two traffic categories are represented:

- Low-latency traffic
- Voice traffic

The simulation uses 160 packets per UE in the tested configuration.

The exact application type, packet-generation interval, start time, and traffic direction should be confirmed directly from the C++ implementation.

A Poisson arrival process is **not assumed** unless explicitly configured in the source code.

---

## 6. Implementation and Measurement

### 6.1 Handover Procedure

A handover is initiated at:

$$
t_{\mathrm{HO}}=1.2\ \mathrm{s}
$$

The implementation identifies the serving gNB and selects the alternative gNB as the target.

This avoids assuming that every UE initially connects to the same cell.

Successful handover execution was observed for all tested UE counts.

### 6.2 FlowMonitor-Based ADT

The simulation collects packet delay statistics using ns-3 FlowMonitor.

For flow $f$, FlowMonitor provides:

- `delaySum`: sum of packet delays
- `rxPackets`: number of successfully received packets

The combined packet-weighted ADT is calculated as:

$$
\boxed{
ADT_{\mathrm{ms}}=
1000\cdot
\frac{\sum_f \mathrm{delaySum}_f}
{\sum_f \mathrm{rxPackets}_f}
}
$$

Here, `delaySum` is expressed in seconds.

This approach weights each received packet equally rather than averaging flow means with equal weight.

**Measurement limitation:** Lost packets do not contribute to the average delivery time. Packet loss must therefore be considered separately when interpreting latency under congestion.

### 6.3 Experimental Procedure

For each scenario:

1. Select the number of UEs.
2. Initialize the network topology.
3. Configure the UDP applications.
4. Run the simulation for 2 seconds.
5. Execute the scheduled handover.
6. Collect FlowMonitor statistics.
7. Calculate the packet-weighted ADT.
8. Record the result.

The UE count is varied from 1 to 6.

Two scenarios are evaluated for each UE count:

$$
N_{\mathrm{configurations}}=6\times2=12
$$

These are 12 scenario configurations, not 12 independent statistical repetitions of the same configuration.

---

## 7. Numerical Results

### 7.1 Measured Average Delivery Time

| UEs | Terrestrial ADT (ms) | Satellite ADT (ms) | Difference (ms) |
|---:|---:|---:|---:|
| 1 | 0.347261 | 4.345699 | 3.998438 |
| 2 | 0.524801 | 4.524229 | 3.999428 |
| 3 | 0.493914 | 4.492360 | 3.998446 |
| 4 | 0.661925 | 4.663781 | 4.001856 |
| 5 | 0.547904 | 4.548245 | 4.000341 |
| 6 | 0.831457 | 4.830424 | 3.998967 |

The numerical results are available in:

`results/A4_Figure4_results.csv`

### 7.2 Reproduced Figure

![Reproduced Figure 4](results/figure4-reproduction.png)

**Observation 1:** The satellite scenario has a consistently higher ADT than the terrestrial scenario.

**Observation 2:** The difference remains close to 4 ms across all six UE counts.

**Observation 3:** The terrestrial ADT does not increase monotonically with the UE count in these measurements.

**Interpretation:** The additional fixed propagation delay is the dominant contributor to the measured difference between the two scenarios.

The variations within each curve may reflect scheduling, traffic interactions, handover behavior, or other simulation effects. Their exact causes have not been isolated experimentally.

### 7.3 Difference Between Scenarios

For UE count $n$:

$$
\Delta ADT(n)=ADT_{\mathrm{sat}}(n)-ADT_{\mathrm{terr}}(n)
$$

The mean difference across all six tested UE counts is:

$$
\overline{\Delta ADT}
=\frac{1}{6}\sum_{n=1}^{6}\Delta ADT(n)
$$

$$
\boxed{\overline{\Delta ADT}\approx3.9996\ \mathrm{ms}}
$$

This agrees closely with the configured additional propagation delay of approximately 4 ms.

The agreement verifies the expected delay offset in the implemented simplified model.

It does **not** independently validate the full satellite network model of the reference paper.

---

## 8. Analytical Cross-Check

### 8.1 Expected Relationship

Under the simplifying assumption that the satellite and terrestrial scenarios are otherwise equivalent:

$$
ADT_{\mathrm{sat}}\approx
ADT_{\mathrm{terr}}+D_{\mathrm{extra}}
$$

with:

$$
D_{\mathrm{extra}}\approx4.0\ \mathrm{ms}
$$

Therefore:

$$
\boxed{
ADT_{\mathrm{sat}}-ADT_{\mathrm{terr}}
\approx4.0\ \mathrm{ms}
}
$$

### 8.2 Numerical Example

For one UE:

$$
ADT_{\mathrm{terr}}=0.347261\ \mathrm{ms}
$$

$$
ADT_{\mathrm{sat}}=4.345699\ \mathrm{ms}
$$

Thus:

$$
\Delta ADT=4.345699-0.347261
$$

$$
\boxed{\Delta ADT=3.998438\ \mathrm{ms}}
$$

The difference from the nominal 4 ms delay is:

$$
\epsilon=3.998438-4.0
$$

$$
\boxed{\epsilon=-0.001562\ \mathrm{ms}}
$$

This corresponds to approximately $-1.56\ \mu\mathrm{s}$.

**Conclusion:** The measured delay offset is consistent with the expected additional propagation delay.

However, this check is primarily an implementation consistency test because the delay was explicitly introduced into the satellite scenario.

---

## 9. Comparison with the Reference Paper

### 9.1 Methodological Comparison

| Aspect | Reference Paper | Our Reproduction |
|---|---|---|
| Main topic | Integrated satellite-terrestrial 5G | Simplified satellite-terrestrial 5G |
| Simulator | ns-3-based simulator | ns-3 with 5G-LENA |
| Target metric | Packet Average Delivery Time | Packet-weighted ADT |
| Independent variable | Number of UEs | Number of UEs, 1–6 |
| Satellite representation | Integrated satellite network simulation | Fixed additional backhaul delay |
| Mobility and propagation | Paper-specific models | Simplified configuration |
| Handover | Paper-specific configuration | Scheduled gNB-to-gNB handover |
| Result comparison | Figure 4 | Reproduced ADT curve |

### 9.2 What Was Reproduced?

The reproduction successfully demonstrates:

- Terrestrial and satellite scenario comparison
- ADT measurement using ns-3
- UE-count variation
- Handover execution
- A measurable satellite-related latency offset

### 9.3 What Was Not Reproduced?

The following aspects are not established as equivalent to the original paper:

- Complete satellite radio propagation
- Satellite orbital motion
- Satellite visibility and geometry
- Full network architecture
- All original traffic parameters
- All original mobility settings
- Exact numerical values from Figure 4

### 9.4 Interpretation

The results are consistent with the general expectation that longer propagation paths can increase packet delivery time.

However, the simplified model cannot establish quantitative agreement with the original paper.

A numerical comparison using digitized Figure 4 data and matched simulation parameters would be required for a stronger reproduction claim.

---

## 10. Validation Status and Limitations

### 10.1 Completed Checks

| Check | Result |
|---|---|
| Both simulation programs execute | Passed |
| UE-count sweep from 1 to 6 | Passed |
| Scheduled handover | Passed |
| ADT measurement | Passed |
| CSV result generation | Passed |
| Result visualization | Passed |
| Expected additional delay | Consistent with measurements |

### 10.2 Statistical Limitations

The current results consist of one reported measurement for each scenario and UE-count configuration.

No repeated-run confidence intervals have been calculated.

Therefore, the results should not be interpreted as statistically precise estimates of the expected ADT under random variation.

For future experiments, repeated simulations using independent random-number streams could be performed.

For $R$ independent runs, the sample mean would be:

$$
\overline{ADT}=\frac{1}{R}\sum_{r=1}^{R}ADT_r
$$

The sample standard deviation would be:

$$
s=\sqrt{
\frac{1}{R-1}
\sum_{r=1}^{R}
(ADT_r-\overline{ADT})^2
}
$$

A two-sided 95% confidence interval could then be calculated as:

$$
CI_{95\%}=
\overline{ADT}
\pm
t_{0.975,R-1}\frac{s}{\sqrt{R}}
$$

These equations describe a possible extension; confidence intervals have not been produced for the current results.

### 10.3 Model Limitations

The current satellite scenario is based on a fixed delay approximation.

It does not include:

- Time-varying satellite position
- Elevation-dependent propagation distance
- Doppler shift
- Satellite-specific radio channel conditions
- Dynamic satellite visibility
- Inter-satellite routing
- Satellite handover mechanisms

The simulation is therefore suitable as a simplified baseline, not as a full physical validation of an NTN system.

---

## 11. Issues and Lessons Learned

### 11.1 Handover Target Selection

A fixed assumption about the initial serving gNB was not reliable.

The implementation was adjusted to determine the serving cell dynamically and select the alternative gNB as the handover target.

This allowed successful handover execution for the tested UE counts.

### 11.2 Measurement Aggregation

For multiple flows, averaging individual flow delays without considering packet counts can introduce weighting errors.

The implemented packet-weighted calculation uses total delay divided by total successfully received packets.

### 11.3 Satellite Model Simplification

Implementing a complete satellite-terrestrial system requires substantially more configuration than adding a propagation delay.

The simplified model makes it possible to investigate the first-order influence of propagation delay while keeping the experiment reproducible.

However, the resulting measurements cannot isolate more complex satellite effects.

### 11.4 Main Technical Lesson

A simulation result matching an expected formula is not necessarily an independent validation.

In this project, the approximately 4 ms difference is expected because the satellite scenario explicitly includes an additional propagation delay.

The important distinction is between:

1. Correct implementation of the configured model
2. Reproduction of the original research methodology
3. Validation against independent reference results

The present work primarily establishes the first point and a limited qualitative comparison for the second.

---

## 12. Future Work

The current implementation provides a starting point for more realistic NTN experiments.

### 12.1 Satellite Altitude Variation

Vary the assumed propagation distance and investigate:

$$
ADT(h)\approx ADT_0+\frac{d(h)}{c}
$$

This would allow the influence of satellite geometry on ADT to be studied.

### 12.2 Traffic Load Variation

Increase the offered traffic load while keeping the topology fixed.

This would help distinguish propagation delay from queueing and scheduling effects.

### 12.3 Repeated Simulations

Perform multiple runs per configuration and calculate confidence intervals.

This would make it possible to assess the statistical stability of the ADT measurements.

### 12.4 More Realistic Satellite Modeling

Introduce satellite-specific channel, geometry, mobility, or routing models where supported.

Such extensions would enable a stronger comparison with the original research.

---

## 13. Conclusion

The A4 baseline reproduction was successfully implemented using ns-3 and 5G-LENA.

The experiments evaluated two scenarios with 1–6 UEs and measured the average packet delivery time.

The satellite scenario produced approximately 4 ms higher ADT than the terrestrial scenario across the tested configurations.

This difference is consistent with the additional fixed propagation delay introduced into the simplified satellite model.

The project demonstrates a reproducible implementation and measurement workflow.

However, it is not an exact reproduction of the original satellite-terrestrial simulator.

Further validation, matched experimental settings, and more realistic satellite modeling would be required to establish quantitative agreement with the reference paper.

---

## 14. Reproduction Instructions

### Source Files

```text
A4-baseline/
├── src/
│   ├── a4-terrestrial.cc
│   ├── a4-satellite.cc
│   └── a4-baseline-handover-working.cc
├── results/
│   ├── A4_Figure4_results.csv
│   └── figure4-reproduction.png
├── references/
│   ├── paperlinks.md
│   └── reference_chart.png
└── study-note.md
```

### Execution

Copy the terrestrial and satellite C++ source files into the ns-3 `scratch` directory.

From the ns-3 root directory:

```bash
for n in 1 2 3 4 5 6; do
  /usr/bin/python3 ./ns3 run "scratch/a4-terrestrial --ueCount=$n"
  /usr/bin/python3 ./ns3 run "scratch/a4-satellite --ueCount=$n"
done
```

The ADT values reported by the simulations can be compared with the results CSV.

The exact numerical results may depend on the simulator configuration, software versions, and random-number settings.

---

## 15. References

[1] N. Badini, M. Marchese, and F. Patrone, "NS-3-based 5G Satellite-Terrestrial Integrated Network Simulator," in *Proc. 2022 IEEE 21st Mediterranean Electrotechnical Conference (MELECON)*, 2022, doi: 10.1109/MELECON53508.2022.9843098.

[2] ns-3 Consortium, *ns-3 Network Simulator*. https://www.nsnam.org/

[3] 5G-LENA, *NR Module for ns-3*. https://5g-lena.cttc.es/

Additional paper links: [references/paperlinks.md](references/paperlinks.md).
