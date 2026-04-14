from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
import random


ACTION_TO_ARROW = {0: "↑", 1: "↓", 2: "←", 3: "→"}


@dataclass(slots=True)
class PolicyDecision:
    action: int
    arrow: str


class QLearningAgent:
    def __init__(
        self,
        alpha: float = 0.1,
        gamma: float = 0.95,
        epsilon: float = 0.2,
        epsilon_decay: float = 0.997,
        epsilon_min: float = 0.03,
        seed: int | None = 42,
    ) -> None:
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.epsilon_decay = epsilon_decay
        self.epsilon_min = epsilon_min
        self.rng = random.Random(seed)
        self.q_table: dict[tuple[tuple[int, int], int], float] = defaultdict(float)

    def choose_action(self, state: tuple[int, int], action_count: int = 4) -> int:
        if self.rng.random() < self.epsilon:
            return self.rng.randrange(action_count)
        return self.best_action(state, action_count)

    def best_action(self, state: tuple[int, int], action_count: int = 4) -> int:
        best_action = 0
        best_value = self.q_table[(state, 0)]
        for action in range(1, action_count):
            value = self.q_table[(state, action)]
            if value > best_value:
                best_action = action
                best_value = value
        return best_action

    def update(self, state: tuple[int, int], action: int, reward: float, next_state: tuple[int, int], done: bool, action_count: int = 4) -> None:
        current = self.q_table[(state, action)]
        future = 0.0 if done else max(self.q_table[(next_state, a)] for a in range(action_count))
        target = reward + self.gamma * future
        self.q_table[(state, action)] = current + self.alpha * (target - current)

    def q_value(self, state: tuple[int, int], action: int) -> float:
        return self.q_table[(state, action)]

    def policy_arrow(self, state: tuple[int, int], action_count: int = 4) -> str:
        return ACTION_TO_ARROW[self.best_action(state, action_count)]

    def decay_epsilon(self) -> None:
        self.epsilon = max(self.epsilon_min, self.epsilon * self.epsilon_decay)
