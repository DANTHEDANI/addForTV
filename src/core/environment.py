from __future__ import annotations

from dataclasses import dataclass

from src.core.config import GridConfig, RewardConfig


@dataclass(slots=True)
class EpisodeResult:
    reward: float
    steps: int
    reached_goal: bool
    hit_trap: bool
    path: list[tuple[int, int]]


class DroneEnvironment:
    ACTIONS = ((0, -1), (0, 1), (-1, 0), (1, 0))

    def __init__(
        self,
        grid: GridConfig,
        rewards: RewardConfig,
        wind_vector: tuple[int, int],
    ) -> None:
        self.width = grid.width
        self.height = grid.height
        self.start = grid.start
        self.goal = grid.goal
        self.rewards = rewards
        self.wind_vector = wind_vector
        self.buildings: set[tuple[int, int]] = set()
        self.traps: set[tuple[int, int]] = set()
        self.winds: set[tuple[int, int]] = set()
        self.state = self.start

    def reset(self) -> tuple[int, int]:
        self.state = self.start
        return self.state

    def in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height

    def clear_cell(self, x: int, y: int) -> None:
        point = (x, y)
        self.buildings.discard(point)
        self.traps.discard(point)
        self.winds.discard(point)
        if self.start == point:
            self.start = point
        if self.goal == point:
            self.goal = point

    def update_cell(self, x: int, y: int, kind: str | None) -> None:
        point = (x, y)
        self.clear_cell(x, y)
        if kind is None or point in {self.start, self.goal}:
            return
        if kind == "building":
            self.buildings.add(point)
        elif kind == "trap":
            self.traps.add(point)
        elif kind == "wind":
            self.winds.add(point)
        elif kind == "start":
            self.start = point
        elif kind == "goal":
            self.goal = point

    def cell_kind(self, x: int, y: int) -> str:
        point = (x, y)
        if point == self.start:
            return "start"
        if point == self.goal:
            return "goal"
        if point in self.buildings:
            return "building"
        if point in self.traps:
            return "trap"
        if point in self.winds:
            return "wind"
        return "empty"

    def step(self, action: int) -> tuple[tuple[int, int], float, bool, dict[str, bool]]:
        next_state, reward, done, info = self.transition(self.state, action)
        self.state = next_state
        return next_state, reward, done, info

    def transition(self, state: tuple[int, int], action: int) -> tuple[tuple[int, int], float, bool, dict[str, bool]]:
        dx, dy = self.ACTIONS[action]
        x, y = state
        nx, ny = x + dx, y + dy
        if not self.in_bounds(nx, ny) or (nx, ny) in self.buildings:
            return state, self.rewards.collision, False, {"blocked": True, "goal": False, "trap": False, "wind": False}

        proposed = (nx, ny)
        wind_applied = False

        if proposed in self.winds:
            wind_applied = True
            wx, wy = self.wind_vector
            px, py = nx + wx, ny + wy
            if self.in_bounds(px, py) and (px, py) not in self.buildings:
                proposed = (px, py)

        if proposed in self.traps:
            return proposed, self.rewards.trap, True, {"blocked": False, "goal": False, "trap": True, "wind": wind_applied}

        if proposed == self.goal:
            return proposed, self.rewards.goal, True, {"blocked": False, "goal": True, "trap": False, "wind": wind_applied}

        reward = self.rewards.wind if wind_applied else self.rewards.step
        return proposed, reward, False, {"blocked": False, "goal": False, "trap": False, "wind": wind_applied}
