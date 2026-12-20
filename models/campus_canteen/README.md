# Campus Canteen Queue Simulation

## Overview

This model simulates student arrivals and service queues
at a university canteen during lunchtime.

The objective is to investigate how queue-selection
strategies and serving capacity affect average waiting
times during periods of high demand.

## Model Rules

- Students arrive at random intervals during a 60-minute
  lunch period.
- Arrival rates increase during peak lunchtime.
- Each student requires between 1 and 3 minutes of service.
- Counters serve students on a first-in, first-out basis.
- Students choose a counter using one of two strategies:
  - **Random Queue:** Select a counter randomly.
  - **Shortest Queue:** Select the counter with the fewest
    students waiting or receiving service.
- After the arrival period ends, all remaining students
  are served.

## Mesa Features Used

- `Agent` and `Model` for simulation structure.
- Multiple agent classes representing students and counters.
- `schedule_event()` for student arrivals and service
  completion events.
- `run_until()` for advancing simulation time.
- `model.time` for calculating waiting times.
- Seeded random number generation for reproducibility.

## Experimental Setup

The model compares both queue-selection strategies using
identical arrival and service-time workloads across
30 simulations for each counter configuration.

| Parameter | Value |
|-----------|-------|
| Arrival period | 60 minutes |
| Early arrival rate | 0.5 students/minute |
| Peak arrival rate | 1.8 students/minute |
| Late arrival rate | 0.5 students/minute |
| Service duration | 1–3 minutes |
| Number of counters | 2, 3, 4 |
| Simulation runs per configuration | 30 |

## Results

Approximate values obtained from the simulation graphs:

| Counters | Random Queue (min) | Shortest Queue (min) | Reduction |
|----------|--------------------|----------------------|-----------|
| 2 | 11.8 | 10.8 | 8.5% |
| 3 | 4.4 | 3.0 | 32% |
| 4 | 2.2 | 0.85 | 61% |

## Observations

- With two counters, limited serving capacity results in
  substantial congestion under both strategies.
- Increasing the number of counters reduces average
  waiting times.
- The shortest-queue strategy achieves lower average
  waiting times across all three tested configurations.
- Its relative effectiveness increases as serving
  capacity improves.
- Queue-selection strategies alone cannot fully compensate
  for insufficient serving capacity.

## Validation

Assertions check that:

- Every arriving student eventually receives service.
- Waiting times are non-negative.
- All students complete their service before the
  simulation finishes.

## Limitations

- Arrival rates and service durations are hypothetical,
  not measured from an actual university canteen.
- Counters are assumed to operate under similar conditions.
- Students do not leave or switch queues after joining.
- Students choosing the shortest queue have complete
  knowledge of counter occupancy.

## What I Learned

- **Event-driven simulation:** Unlike the Boltzmann Wealth
  Model, this model schedules events at specific times
  instead of activating every agent at each simulation step.

- **Multiple agent types:** Students and serving counters
  have different responsibilities and interact to model
  a real-world queuing system.

- **Resource constraints:** Choosing a better queue can
  reduce waiting times, but it cannot completely compensate
  for insufficient serving capacity.

- **Model validation:** Assertions help verify that all
  students complete service and waiting times remain
  non-negative.

## Future Improvements

- Introduce students with different patience levels.
- Allow students to switch queues or leave.
- Model counters with different service speeds.
- Collect real-world arrival and service-time data.
- Explore alternative queue-selection strategies.

## How to Run

Install dependencies:

```bash
pip install mesa matplotlib
```

Run the simulation from the repository root:

```bash
python models/campus_canteen/model.py
```

## AI Assistance

ChatGPT was used for model brainstorming, understanding
Mesa's event scheduling API, code generation, and
documentation assistance. The simulations and experiments
were executed locally.

## References

- [Mesa: Event Scheduling and Time](https://mesa.readthedocs.io/latest/tutorials/3_event_scheduling.html)
- [Mesa: Discrete Event Simulation](https://mesa.readthedocs.io/latest/tutorials/11_discrete_event_simulation.html)