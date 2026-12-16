# Final Project – Impact of Traffic Randomness on Packet Delay in LEO Satellite Networks

- **Student:** Patrick Hueber
- **Student ID:** F11502008
- **Course:** Multimedia Wireless Networks (ET5907701)
- **University:** National Taiwan University of Science and Technology
- **Track:** Advanced Path
- **Submission:** December 2026

---

## 1. Problem Statement and Motivation

Low Earth Orbit (LEO) satellite networks provide connectivity in areas where terrestrial communication infrastructure is unavailable or insufficient. Compared to terrestrial networks, satellite communication introduces additional propagation delay due to the distance between the transmitter and receiver.

However, propagation delay is not the only component of end-to-end latency. Network congestion, packet scheduling, buffering and traffic arrival patterns can also influence the Quality of Service (QoS).

In Assignment 4, a simplified satellite communication scenario was implemented using ns-3 and 5G-LENA. The results demonstrated the additional propagation delay associated with a satellite-like connection.

The objective of this final project is to extend the existing simulation by investigating the influence of packet arrival randomness on network performance.

### Research Question

How does changing from periodic packet generation to Poisson packet generation influence average packet delay, jitter and packet delivery ratio under different network loads?

Both traffic models use the same expected packet generation rate to enable a fair comparison.

## 2. Related Work

### 2.1 Queuing Delay in LEO Satellite Networks

Hernández Marcano et al. investigated queuing delay in time-varying satellite communication channels.

Their work demonstrates the importance of considering traffic arrivals and queuing behavior in addition to propagation delay when evaluating satellite networks.

Poisson traffic is particularly relevant because it represents randomly occurring packet arrivals rather than strictly periodic transmissions.

### 2.2 NS-3-Based Satellite-Terrestrial Network Simulation

Badini, Marchese and Patrone presented an ns-3-based simulation approach for satellite-terrestrial integrated networks.

Their work provides a reference for evaluating average packet delay in satellite communication scenarios with different numbers of user equipment devices.

This publication was used as the reference for the Assignment 4 baseline reproduction.

### 2.3 Research Gap

| Publication | Main Contribution | Focus of This Project |
|---|---|---|
| Hernández Marcano et al. | Queuing delay in time-varying satellite channels | Comparison of traffic arrival distributions |
| Badini et al. | Satellite-terrestrial network simulation | Extension of the reproduced delay scenario |

This project combines the simplified satellite simulation approach with a controlled comparison of periodic and stochastic traffic generation.

## 3. System Model and Simulation Setup

The simulation consists of two 5G base stations (gNBs), a variable number of user equipment devices (UEs), a core network and a remote host.

The satellite connection is represented by an additional constant propagation delay.

### 3.1 Satellite Propagation Delay

An assumed satellite altitude of 600 km is used.

For two assumed propagation segments of 600 km each:

    d = 2 * 600,000 m

Using the speed of light:

    c = 299,792,458 m/s

The additional propagation delay is:

    t_prop = d / c

    t_prop = 4.003 ms

This represents a simplified satellite-like propagation model rather than a complete orbital satellite system.

### 3.2 Simulation Parameters

| Parameter | Configuration |
|---|---|
| Simulator | ns-3.46 |
| 5G Module | 5G-LENA |
| Number of gNBs | 2 |
| Number of UEs | 1, 2, 3, 4, 5, 6 |
| Assumed satellite altitude | 600 km |
| Additional propagation delay | Approximately 4 ms |
| Transport protocol | UDP |
| Packet size | 1280 bytes |
| Packet generation rate | 10,000 packets/s per UE |
| Traffic models | Periodic and Poisson |
| Simulation duration | 2 seconds |
| Traffic start | 0.4 seconds |
| Traffic stop | 1.95 seconds |
| Handover request | 1.2 seconds |
| Planned RNG runs per configuration | 10 |
| Planned simulations | 120 |
| Successfully completed simulations | 101 |

The expected application-layer offered load per UE is:

    R = 10,000 * 1280 * 8

    R = 102.4 Mbit/s

Consequently, the expected aggregate offered load increases with the number of UEs.

| Number of UEs | Expected Offered Load |
|---:|---:|
| 1 | 102.4 Mbit/s |
| 2 | 204.8 Mbit/s |
| 3 | 307.2 Mbit/s |
| 4 | 409.6 Mbit/s |
| 5 | 512.0 Mbit/s |
| 6 | 614.4 Mbit/s |

These values represent generated application traffic and not measured network throughput.

## 4. Assignment 4 Baseline Reproduction

Assignment 4 investigated the difference between terrestrial and satellite-like communication scenarios.

The satellite scenario was implemented by introducing an additional constant propagation delay into the network connection.

![Assignment 4 Baseline Reproduction](../A4-baseline/results/figure4-reproduction.png)

The reproduced results showed an additional average packet delay of approximately 4 ms in the satellite scenario.

| Number of UEs | Additional Average Delay |
|---:|---:|
| 1 | 3.9984 ms |
| 2 | 3.9994 ms |
| 3 | 3.9984 ms |
| 4 | 4.0019 ms |
| 5 | 4.0003 ms |
| 6 | 3.9990 ms |

The results were consistent with the theoretical propagation delay.

The final project extends this baseline by introducing two different packet arrival models. The satellite-like propagation delay remains constant throughout the final experiments.

The original Assignment 4 implementation was preserved separately.

## 5. Implementation: Periodic and Poisson Traffic

### 5.1 Periodic Traffic

Periodic traffic generates packets at constant time intervals.

For a packet generation rate lambda:

    T = 1 / lambda

With lambda = 10,000 packets/s:

    T = 0.0001 s = 100 microseconds

Every packet is generated after the same interval.

This traffic model represents applications with regular packet generation behavior.

### 5.2 Poisson Traffic

Poisson traffic generates packets using exponentially distributed inter-arrival times.

The probability density function is:

    f(t) = lambda * exp(-lambda * t), t >= 0

The expected inter-arrival time is:

    E[T] = 1 / lambda

Therefore, both traffic models have the same expected packet generation rate.

However, Poisson traffic can generate several packets within a short period, followed by longer intervals without packet arrivals.

This randomness may influence buffering, scheduling and packet delay.

The actual number of generated packets can vary between Poisson simulation runs.

### 5.3 C++ Implementation

The original traffic generation mechanism was extended with a custom UDP packet generator.

The generator supports both periodic and exponentially distributed packet intervals.

The implementation follows this principle:

```cpp
double interval;

if (poisson)
{
    interval = rng->GetValue();
}
else
{
    interval = 1.0 / rate;
}
```

This illustrative code shows the central difference between the two traffic models.

Both models use the same packet size, expected generation rate and network configuration.

The traffic model can be selected through the command-line parameter:

    --poisson=0

or:

    --poisson=1

Separate random-variable streams are assigned to traffic generators.

The implementation is available in:

    src/final-traffic.cc

## 6. Experimental Methodology

The experiment was designed to evaluate six different UE configurations using two traffic models and ten RNG run indices.

The total number of planned simulations was:

    6 * 2 * 10 = 120

A total of 101 simulations completed successfully and produced usable results.

The remaining 19 planned runs did not produce completed results. Several runs terminated due to a PDCP assertion, while the final four planned runs were not completed before the simulation campaign was stopped.

Only completed simulations were included in the numerical analysis.

### 6.1 Average Delay Time (ADT)

Average Delay Time represents the average end-to-end delay of successfully received packets.

    ADT = Sum of received packet delays / Received packets

The result is expressed in milliseconds.

### 6.2 Jitter

Jitter represents the variation in packet delay between consecutive received packets within a flow.

The FlowMonitor jitter statistics are aggregated across the received flows.

Lower jitter generally indicates more consistent packet delivery timing.

### 6.3 Packet Delivery Ratio (PDR)

Packet Delivery Ratio is calculated as:

    PDR = Received packets / Transmitted packets * 100%

Packets that have not arrived before the simulation ends reduce the measured PDR. Therefore, a reduced PDR does not necessarily indicate that all missing packets were permanently dropped.

### 6.4 Statistical Evaluation

The arithmetic mean of each metric was calculated across the successful simulation runs for each configuration.

The sample standard deviation of ADT was also calculated to describe variation between runs.

The number of successful repetitions differs between configurations. Consequently, comparisons with small or unequal sample sizes must be interpreted carefully.

## 7. Experimental Results

### 7.1 Average Delay Time

![Average Delay Time](figures/adt.png)

| UEs | Periodic ADT (ms) | Poisson ADT (ms) | Relative Difference |
|---:|---:|---:|---:|
| 1 | 4.3163 | 4.3630 | +1.08% |
| 2 | 4.6074 | 4.6475 | +0.87% |
| 3 | 46.6922 | 51.7460 | +10.82% |
| 4 | 76.6093 | 73.5237 | -4.03% |
| 5 | 179.7531 | 180.5128 | +0.42% |
| 6 | 302.8166 | 303.5726 | +0.25% |

For one and two UEs, the average packet delay remains below 5 ms.

The additional delay caused by Poisson traffic is relatively small in these configurations.

A significant increase in delay can be observed when the number of UEs increases from two to three.

At three UEs, the mean delay increases from 46.6922 ms for periodic traffic to 51.7460 ms for Poisson traffic.

This corresponds to an observed relative increase of approximately 10.82%.

However, the variation between simulation runs is substantial in this configuration. The observed difference should therefore not be interpreted as a statistically established causal effect.

At five and six UEs, the relative difference between the traffic models becomes smaller than 1%.

The results indicate that increasing network load has a much stronger influence on average packet delay than changing the packet arrival distribution.

### 7.2 Jitter

![Mean Jitter](figures/jitter.png)

| UEs | Periodic Jitter (ms) | Poisson Jitter (ms) |
|---:|---:|---:|
| 1 | 0.0300 | 0.0347 |
| 2 | 0.0750 | 0.0612 |
| 3 | 0.0897 | 0.0991 |
| 4 | 0.1024 | 0.1221 |
| 5 | 0.1085 | 0.1322 |
| 6 | 0.1138 | 0.1390 |

Poisson traffic produces higher mean jitter in five of the six investigated UE configurations.

At six UEs, jitter increases from 0.1138 ms to 0.1390 ms.

This corresponds to an increase of approximately 22.1%.

The result is consistent with the irregular packet arrival intervals of Poisson traffic potentially influencing packet scheduling and buffering.

However, the two-UE configuration shows that Poisson traffic does not necessarily increase jitter under every network condition.

### 7.3 Packet Delivery Ratio

![Packet Delivery Ratio](figures/pdr.png)

| UEs | Periodic PDR (%) | Poisson PDR (%) |
|---:|---:|---:|
| 1 | 99.9806 | 99.9767 |
| 2 | 99.9903 | 99.9871 |
| 3 | 82.2525 | 80.2837 |
| 4 | 87.1027 | 87.0017 |
| 5 | 73.5295 | 73.5414 |
| 6 | 61.2848 | 61.2210 |

For one and two UEs, almost all transmitted packets are received.

At higher UE counts, the packet delivery ratio decreases substantially.

At six UEs, only approximately 61% of transmitted packets are received before the simulation ends.

The difference between periodic and Poisson traffic is relatively small in most configurations.

The results suggest that network load is the dominant factor affecting packet delivery in the investigated scenario.

### 7.4 Statistical Variation and Successful Runs

| UEs | Periodic Runs | Periodic ADT SD (ms) | Poisson Runs | Poisson ADT SD (ms) |
|---:|---:|---:|---:|---:|
| 1 | 10 | 0.0000 | 10 | 0.0011 |
| 2 | 10 | 0.0000 | 10 | 0.0027 |
| 3 | 10 | 11.4421 | 8 | 6.0214 |
| 4 | 6 | 3.3844 | 3 | 3.7434 |
| 5 | 8 | 4.6136 | 8 | 6.2433 |
| 6 | 9 | 7.9321 | 9 | 9.2706 |
| **Total** | **53** | - | **48** | - |

The standard deviation is particularly noticeable at three UEs.

This suggests that the transition between low-load and congested operation is sensitive to simulation conditions.

The four-UE configuration contains only three successful Poisson runs. Its results are therefore less reliable than the other configurations.

The figures show sample standard deviations rather than confidence intervals.

## 8. Discussion

### 8.1 Low Network Load

At one and two UEs, both traffic models achieve low delay and nearly complete packet delivery.

The constant satellite-like propagation delay represents a substantial component of the measured end-to-end delay.

The additional randomness introduced by Poisson traffic has only a small observed influence on average delay.

### 8.2 Transition Towards Congestion

At three UEs, a significant increase in average delay and a reduction in packet delivery ratio can be observed.

The irregular packet arrivals of Poisson traffic may temporarily increase the number of packets waiting for transmission.

This could explain part of the observed delay difference between the traffic models.

However, queue occupancy was not directly measured, so this explanation remains a hypothesis.

### 8.3 High Network Load

At five and six UEs, both traffic models experience high average delay and reduced packet delivery ratios.

The expected offered load reaches 614.4 Mbit/s at six UEs.

Under these conditions, the difference between periodic and Poisson traffic becomes relatively small compared to the overall delay.

The results suggest that congestion-related effects dominate the influence of packet arrival randomness at high offered loads.

### 8.4 Performance Trade-Off

Periodic traffic generally produces lower jitter, while Poisson traffic represents a more stochastic traffic arrival process.

However, neither traffic model provides a consistent improvement across all evaluated metrics and configurations.

The final project therefore does not demonstrate a universally superior traffic model.

Instead, it identifies conditions under which traffic randomness may become relevant to QoS performance.

## 9. Limitations and Future Work

### 9.1 Simplified Satellite Model

The satellite connection is represented by a constant additional propagation delay.

Satellite movement, changing propagation distances, atmospheric effects, Doppler shifts and realistic orbital geometry are not explicitly modeled.

Consequently, the results should not be generalized to complete operational LEO satellite networks.

### 9.2 Simulator Assertions

Several simulation runs terminated with the following assertion:

    NS_ASSERT failed, cond="m_dcBit == DATA_PDU"

The assertion occurred in:

    nr-pdcp-header.cc

The exact root cause was not established.

Failed simulations were excluded from the numerical evaluation. This reduces the sample size and may introduce selection bias.

### 9.3 Limited Simulation Duration

Each simulation lasts two seconds.

Traffic generation stops 50 ms before the simulation ends.

Under high network load, some packets may remain buffered or in transit when the simulation terminates.

A longer observation and drain period would help distinguish permanent packet loss from incomplete delivery.

### 9.4 Statistical Limitations

Although more than 100 simulations completed successfully, the number of repetitions differs between configurations.

The reported comparisons use available successful runs rather than exclusively matching RNG run pairs.

No formal statistical significance test was performed.

### 9.5 Additional Evaluation

Future work could include:

- Longer simulation durations.
- Additional RNG runs.
- Different packet sizes and traffic generation rates.
- Direct measurement of queue occupancy.
- Separate analysis of individual QoS classes.
- 95th percentile packet delay.
- Additional validation conditions.
- Investigation of the PDCP assertion.

An additional unseen validation condition was not completed in the present evaluation.

## 10. Reproducibility

The final project contains the simulation source code, execution scripts, analysis scripts and generated results.

| File | Description |
|---|---|
| src/final-traffic.cc | Modified C++ simulation |
| run_simulations.sh | Automated simulation execution |
| analysis.py | Statistical evaluation |
| plot_results.py | Figure generation |
| results/summary.csv | Individual successful simulation results |
| figures/adt.png | Average delay comparison |
| figures/jitter.png | Jitter comparison |
| figures/pdr.png | Packet delivery ratio comparison |
| simulation_progress.log | Simulation execution progress |

Example simulation command:

```bash
cd /workspaces/ns-3

/usr/bin/python3 ./ns3 run --no-build \
"final-traffic --gNbNum=2 --ueCount=2 --simTime=2s \
--poisson=1 --RngRun=1 --simTag=poisson-test"
```

The numerical analysis and figures can be regenerated from the repository root:

```bash
python3 final-project/analysis.py
python3 final-project/plot_results.py
```

## 11. AI Assistance

ChatGPT was used to support the implementation of the modified traffic generator, simulation automation, statistical analysis, figure generation and English report preparation.

The simulations were executed in GitHub Codespaces.

The numerical results presented in this report originate from completed simulation runs and were not generated artificially.

During implementation, compilation errors and simulation failures were investigated using terminal output.

The comparison was adjusted to reflect the actual number of successfully completed simulations instead of assuming that all planned runs had succeeded.

## 12. Conclusion

This project investigated the influence of periodic and Poisson packet arrivals on the QoS performance of a simplified satellite-like 5G network.

A total of 101 successful simulations were evaluated across six UE configurations.

The results demonstrate that increasing network load has a substantially stronger influence on average packet delay than changing the packet arrival distribution.

At three UEs, Poisson traffic produced an observed increase in mean delay of approximately 10.82%. At six UEs, the difference decreased to approximately 0.25%.

Poisson traffic produced higher mean jitter in five of the six investigated configurations, including an increase of approximately 22.1% at six UEs.

No consistent improvement in packet delivery ratio was observed for either traffic model.

The results suggest that traffic randomness should be considered when evaluating QoS, particularly near the transition towards congestion. Nevertheless, network load remains the dominant factor in the investigated scenario.

Further simulations and direct queue measurements are required to establish the underlying mechanisms and statistical significance of the observed differences.

## References

[1] N. J. Hernández Marcano et al., "On the Queuing Delay of Time-Varying Channels in Low Earth Orbit Satellite Constellations," IEEE Access, 2021.

https://doi.org/10.1109/ACCESS.2021.3089005

[2] N. Badini, M. Marchese and F. Patrone, "NS-3-based 5G Satellite-Terrestrial Integrated Network Simulator," IEEE MELECON, 2022.

https://doi.org/10.1109/MELECON53508.2022.9843098

[3] ns-3 Network Simulator.

https://www.nsnam.org/

[4] 5G-LENA Network Simulator.

https://5g-lena.cttc.es/

