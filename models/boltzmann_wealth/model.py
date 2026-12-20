import mesa
import matplotlib.pyplot as plt


def calculate_gini(values):
    """Measure inequality in a distribution of wealth."""
    values = sorted(values)
    n = len(values)
    total = sum(values)

    if n == 0 or total == 0:
        return 0.0

    numerator = sum(
        (2 * i - n - 1) * value
        for i, value in enumerate(values, start=1)
    )

    return numerator / (n * total)


class WealthAgent(mesa.Agent):
    def __init__(self, model):
        super().__init__(model)
        self.wealth = 1

    def exchange(self):
        if self.wealth > 0:
            others = [
                agent for agent in self.model.agents
                if agent is not self
            ]

            if others:
                receiver = self.model.random.choice(others)
                self.wealth -= 1
                receiver.wealth += 1


class WealthModel(mesa.Model):
    def __init__(self, n=10, rng=None):
        super().__init__(rng=rng)

        self.num_agents = n

        WealthAgent.create_agents(model=self, n=n)

        self.gini_history = [
            calculate_gini(self.get_wealth())
        ]

    def get_wealth(self):
        return [agent.wealth for agent in self.agents]

    def step(self):
        self.agents.shuffle_do("exchange")

        wealth = self.get_wealth()

        # Validate the simulation rules.
        assert sum(wealth) == self.num_agents
        assert all(value >= 0 for value in wealth)

        self.gini_history.append(
            calculate_gini(wealth)
        )


def simulate(n=10, steps=30, seed=42):
    model = WealthModel(n=n, rng=seed)

    for _ in range(steps):
        model.step()

    return model


if __name__ == "__main__":

    # Single simulation
    model = simulate(n=10, steps=30, seed=42)

    print("Initial wealth:", [1] * model.num_agents)
    print("Final wealth:", model.get_wealth())
    print("Total wealth:", sum(model.get_wealth()))
    print("Final Gini coefficient:",
          round(model.gini_history[-1], 3))

    # Repeat with the same seed to verify reproducibility.
    repeated_model = simulate(n=10, steps=30, seed=42)

    assert model.get_wealth() == repeated_model.get_wealth()

    # Run multiple independent simulations.
    all_wealth = []

    for seed in range(100):
        experiment = simulate(n=10, steps=30, seed=seed)
        all_wealth.extend(experiment.get_wealth())

    # Visualize results.
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    axes[0].hist(
        all_wealth,
        bins=range(max(all_wealth) + 2),
        align="left",
        edgecolor="black",
        color="steelblue"
    )

    axes[0].set_title("Wealth Distribution — 100 Runs")
    axes[0].set_xlabel("Wealth")
    axes[0].set_ylabel("Number of Agents")

    axes[1].plot(model.gini_history, color="darkorange")
    axes[1].set_title("Wealth Inequality Over Time")
    axes[1].set_xlabel("Simulation Step")
    axes[1].set_ylabel("Gini Coefficient")
    axes[1].set_ylim(0, 1)

    plt.tight_layout()
    plt.show()