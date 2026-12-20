import random
from collections import deque
from statistics import mean

import matplotlib.pyplot as plt
import mesa


def generate_workload(seed):
    """Generate arrivals and service times for a lunch period."""
    rng = random.Random(seed)
    arrivals = []

    # Start minute, end minute, arrivals per minute.
    periods = [
        (0, 15, 0.5),
        (15, 45, 1.8),
        (45, 60, 0.5),
    ]

    for start, end, rate in periods:
        time = start

        while True:
            time += rng.expovariate(rate)

            if time >= end:
                break

            service_time = rng.uniform(1, 3)
            arrivals.append((time, service_time))

    return arrivals


class Student(mesa.Agent):
    def __init__(self, model, arrival_time, service_time):
        super().__init__(model)

        self.arrival_time = arrival_time
        self.service_time = service_time
        self.waiting_time = None
        self.completed = False

    def arrive(self):
        counters = self.model.counters

        if self.model.strategy == "random":
            counter = self.model.random.choice(counters)

        else:
            minimum = min(c.load for c in counters)

            candidates = [
                c for c in counters if c.load == minimum
            ]

            counter = self.model.random.choice(candidates)

        counter.join_queue(self)


class Counter(mesa.Agent):
    def __init__(self, model):
        super().__init__(model)

        self.queue = deque()
        self.current_student = None

    @property
    def load(self):
        return len(self.queue) + int(
            self.current_student is not None
        )

    def join_queue(self, student):
        self.queue.append(student)

        if self.current_student is None:
            self.start_service()

    def start_service(self):
        if not self.queue:
            return

        student = self.queue.popleft()
        self.current_student = student

        student.waiting_time = (
            self.model.time - student.arrival_time
        )

        self.model.schedule_event(
            self.finish_service,
            after=student.service_time
        )

    def finish_service(self):
        student = self.current_student

        student.completed = True
        self.model.waiting_times.append(student.waiting_time)

        self.current_student = None

        self.start_service()


class CanteenModel(mesa.Model):
    def __init__(self, workload, strategy,
                 num_counters=3, rng=42):

        super().__init__(rng=rng)

        self.strategy = strategy
        self.waiting_times = []
        self.students = []

        self.counters = [
            Counter(self)
            for _ in range(num_counters)
        ]

        for arrival_time, service_time in workload:
            student = Student(
                self, arrival_time, service_time
            )

            self.students.append(student)

            self.schedule_event(
                student.arrive,
                at=arrival_time
            )

    def average_wait(self):
        return mean(self.waiting_times) if self.waiting_times else 0


def simulate(workload, strategy, seed, num_counters=3):

    model = CanteenModel(
        workload=workload,
        strategy=strategy,
        num_counters=num_counters,
        rng=seed
    )

    # Stop new arrivals after 60 minutes and allow
    # all existing students to finish service.
    drain_time = sum(service for _, service in workload)

    model.run_until(60 + drain_time + 1)

    assert len(model.waiting_times) == len(workload)
    assert all(w >= 0 for w in model.waiting_times)
    assert all(s.completed for s in model.students)

    return model


if __name__ == "__main__":

    random_results = []
    shortest_results = []

    # Compare both strategies using identical workloads.
    for seed in range(30):

        workload = generate_workload(seed)

        random_model = simulate(
            workload, "random", seed
        )

        shortest_model = simulate(
            workload, "shortest", seed
        )

        random_results.append(
            random_model.average_wait()
        )

        shortest_results.append(
            shortest_model.average_wait()
        )

    random_average = mean(random_results)
    shortest_average = mean(shortest_results)

    print("Average waiting time across 30 simulations:")

    print(
        f"Random queue: {random_average:.2f} minutes"
    )

    print(
        f"Shortest queue: {shortest_average:.2f} minutes"
    )

    if random_average > 0:

        improvement = (
            (random_average - shortest_average)
            / random_average
        ) * 100

        print(
            f"Reduction in average wait: {improvement:.2f}%"
        )

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    axes[0].bar(
        ["Random", "Shortest Queue"],
        [random_average, shortest_average],
        color=["steelblue", "seagreen"]
    )

    axes[0].set_ylabel("Average Waiting Time (minutes)")
    axes[0].set_title("Queue Strategy Comparison")

    axes[1].plot(
        random_results, label="Random Queue"
    )

    axes[1].plot(
        shortest_results, label="Shortest Queue"
    )

    axes[1].set_xlabel("Simulation Run")
    axes[1].set_ylabel("Average Waiting Time (minutes)")
    axes[1].set_title("Results Across 30 Runs")
    axes[1].legend()

    plt.tight_layout()
    plt.show()