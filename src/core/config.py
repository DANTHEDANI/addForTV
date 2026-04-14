from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import tomllib


@dataclass(slots=True)
class GridConfig:
    width: int
    height: int
    start: tuple[int, int]
    goal: tuple[int, int]


@dataclass(slots=True)
class RewardConfig:
    step: float
    collision: float
    trap: float
    goal: float
    wind: float


@dataclass(slots=True)
class LearningConfig:
    alpha: float
    gamma: float
    epsilon: float
    epsilon_decay: float
    epsilon_min: float
    seed: int | None


@dataclass(slots=True)
class TrainingConfig:
    max_steps_per_episode: int
    auto_train_per_frame: int


@dataclass(slots=True)
class UIConfig:
    cell_size: int
    panel_width: int
    window_height: int


@dataclass(slots=True)
class SimulationConfig:
    grid: GridConfig
    rewards: RewardConfig
    learning: LearningConfig
    training: TrainingConfig
    wind_vector: tuple[int, int]
    ui: UIConfig


def load_simulation_config(config_path: str | Path) -> SimulationConfig:
    raw = tomllib.loads(Path(config_path).read_text(encoding="utf-8"))
    grid = raw["grid"]
    rewards = raw["rewards"]
    learning = raw["learning"]
    training = raw["training"]
    wind = raw["wind"]
    ui = raw["ui"]
    return SimulationConfig(
        grid=GridConfig(grid["width"], grid["height"], tuple(grid["start"]), tuple(grid["goal"])),
        rewards=RewardConfig(rewards["step"], rewards["collision"], rewards["trap"], rewards["goal"], rewards["wind"]),
        learning=LearningConfig(
            learning["alpha"],
            learning["gamma"],
            learning["epsilon"],
            learning["epsilon_decay"],
            learning["epsilon_min"],
            learning.get("seed"),
        ),
        training=TrainingConfig(training["max_steps_per_episode"], training["auto_train_per_frame"]),
        wind_vector=tuple(wind["vector"]),
        ui=UIConfig(ui["cell_size"], ui["panel_width"], ui["window_height"]),
    )
