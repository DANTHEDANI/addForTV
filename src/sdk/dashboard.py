from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class DashboardMetrics:
    episode: int
    total_reward: float
    epsilon: float
    steps: int
    goal_success_rate: float
