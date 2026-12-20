# Boltzmann Wealth Model

## Overview

This model explores how wealth inequality emerges from simple random exchanges between agents, even when everyone starts with the same wealth and follows the exact same rules.

## Model Rules

- Each agent starts with `1` unit of wealth.
- Agents are activated in random order each step.
- Any agent with wealth `> 0` gives `1` unit to another randomly chosen agent.
- Total wealth stays constant across the entire simulation.

## Mesa Features Used

- `Agent` and `Model` for simulation structure.
- `AgentSet` and `shuffle_do()` for randomized activation.
- Built-in model RNG for reproducible experiments.

## Implementation

- **Single run:** 10 agents over 30 steps, tracking wealth inequality with the Gini coefficient.
- **Repeated simulations:** 100 simulations aggregated to visualize the overall wealth distribution.
- **Checks:** Assertions verify wealth conservation, non-negative wealth, and reproducibility.

## How to Run

Install the dependencies:

```bash
pip install mesa matplotlib
```

Run the simulation:

```bash
python models/boltzmann_wealth/model.py
```

## Experiments and Observations

- Even though every agent starts with equal wealth (Gini = `0.0`), repeated random transfers quickly produce a skewed distribution—many agents drop to `0` wealth while a small number accumulate several units.
- Across 100 simulations, the aggregate wealth distribution is right-skewed, with many agents holding little wealth and fewer agents accumulating larger amounts.
- Total wealth remains conserved at every step, and seeded runs reproduce the exact same outcomes.

## What I Learned

- **Emergent behavior doesn't need complex agents:** Coming from LLM-based agents, it was interesting to see how non-obvious global patterns (like inequality) emerge purely from simple local rules and randomness.
- **Reproducibility matters early:** Using Mesa's built-in seeded RNG made debugging and validating results much easier.
- **Invariants catch bugs fast:** Simple assertions (total wealth conserved, no negative balances) gave immediate confidence that the step logic behaved correctly.

## Future Improvements

- Compare `shuffle_do()` against other agent activation methods.
- Compare wealth distributions and Gini coefficients across different population sizes and step counts.
- Introduce spatial constraints so agents can only trade with neighbors.

## AI Assistance

ChatGPT was used for learning support, implementation guidance, and documentation assistance. All code and experiments were run and verified locally.

## References

- [Mesa: Creating Your First Model](https://mesa.readthedocs.io/latest/tutorials/0_first_model.html)