from __future__ import annotations

from pathlib import Path

from src.core.agent import QLearningAgent
from src.core.config import SimulationConfig, load_simulation_config
from src.core.environment import DroneEnvironment, EpisodeResult
from src.sdk.dashboard import DashboardMetrics


class SimulationSDK:
    def __init__(self, config_path: str | Path = "config/settings.toml") -> None:
        self.config: SimulationConfig = load_simulation_config(config_path)
        self.env = DroneEnvironment(self.config.grid, self.config.rewards, self.config.wind_vector)
        learning = self.config.learning
        self.agent = QLearningAgent(
            alpha=learning.alpha,
            gamma=learning.gamma,
            epsilon=learning.epsilon,
            epsilon_decay=learning.epsilon_decay,
            epsilon_min=learning.epsilon_min,
            seed=learning.seed,
        )
        self.history: list[EpisodeResult] = []
        self.episode = 0
        self.successes = 0
        self.latest = DashboardMetrics(0, 0.0, self.agent.epsilon, 0, 0.0)

    def update_map(self, x: int, y: int, kind: str | None) -> None:
        self.env.update_cell(x, y, kind)
        self._adapt_to_map_change()

    def get_grid_data(self) -> list[list[dict[str, object]]]:
        grid: list[list[dict[str, object]]] = []
        for y in range(self.env.height):
            row = []
            for x in range(self.env.width):
                state = (x, y)
                row.append(
                    {
                        "x": x,
                        "y": y,
                        "kind": self.env.cell_kind(x, y),
                        "heat": self._state_heat(state),
                    }
                )
            grid.append(row)
        return grid

    def get_policy_arrows(self) -> list[list[str]]:
        arrows: list[list[str]] = []
        for y in range(self.env.height):
            row = []
            for x in range(self.env.width):
                kind = self.env.cell_kind(x, y)
                if kind in {"building", "trap"}:
                    row.append("")
                elif kind == "goal":
                    row.append("G")
                elif kind == "start":
                    row.append("A")
                else:
                    row.append(self.agent.policy_arrow((x, y)))
            arrows.append(row)
        return arrows

    def get_best_path(self, limit: int | None = None) -> list[tuple[int, int]]:
        state = self.env.start
        path = [state]
        seen = {state}
        max_steps = limit or self.env.width * self.env.height
        for _ in range(max_steps):
            if state == self.env.goal:
                break
            action = self.agent.best_action(state)
            next_state, _, done, _ = self.env.transition(state, action)
            state = next_state
            if state in seen:
                break
            seen.add(state)
            path.append(state)
            if done:
                break
        return path

    def get_dashboard_metrics(self) -> DashboardMetrics:
        return self.latest

    def get_reward_history(self) -> list[float]:
        return [item.reward for item in self.history]

    def tick_training(self) -> None:
        for _ in range(self.config.training.auto_train_per_frame):
            self.train_episode(self.config.training.max_steps_per_episode)

    def train_episode(self, max_steps: int = 200) -> EpisodeResult:
        state = self.env.reset()
        path = [state]
        reward_total = 0.0
        hit_trap = False
        for step in range(1, max_steps + 1):
            action = self.agent.choose_action(state)
            next_state, reward, done, info = self.env.step(action)
            self.agent.update(state, action, reward, next_state, done)
            reward_total += reward
            path.append(next_state)
            state = next_state
            hit_trap = info["trap"]
            if done:
                result = EpisodeResult(reward_total, step, info["goal"], hit_trap, path)
                break
        else:
            result = EpisodeResult(reward_total, max_steps, False, hit_trap, path)

        self.history.append(result)
        self.episode += 1
        if result.reached_goal:
            self.successes += 1
        self.agent.decay_epsilon()
        self.latest = DashboardMetrics(
            episode=self.episode,
            total_reward=result.reward,
            epsilon=self.agent.epsilon,
            steps=result.steps,
            goal_success_rate=self.successes / self.episode,
        )
        return result

    def _state_heat(self, state: tuple[int, int]) -> float:
        values = [self.agent.q_value(state, action) for action in range(4)]
        max_value = max(values)
        return max(0.0, min(1.0, (max_value + 100.0) / 200.0))

    def _adapt_to_map_change(self) -> None:
        self.agent.q_table.clear()
        for _ in range(10):
            self.train_episode(self.config.training.max_steps_per_episode)
