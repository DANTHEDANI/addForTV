from __future__ import annotations

import importlib

try:
    plt = importlib.import_module("matplotlib.pyplot")
except ModuleNotFoundError:  # pragma: no cover - environment-dependent fallback
    plt = None


class StatsWindow:
    def __init__(self) -> None:
        self.enabled = plt is not None
        if not self.enabled:
            self.fig = None
            self.ax1 = None
            self.ax2 = None
            return

        plt.ion()
        self.fig, (self.ax1, self.ax2) = plt.subplots(2, 1, figsize=(7, 6))
        self.fig.suptitle("Learning Statistics")

    def update(self, history) -> None:
        if not self.enabled:
            return

        rewards = [item.reward for item in history]
        steps = [item.steps for item in history]
        self.ax1.clear()
        self.ax2.clear()
        self.ax1.plot(rewards, color="steelblue")
        self.ax1.set_ylabel("Reward per Episode")
        self.ax2.hist(steps, bins=min(15, max(1, len(steps))), color="seagreen")
        self.ax2.set_ylabel("Episode Length")
        self.ax2.set_xlabel("Steps")
        self.fig.tight_layout()
        self.fig.canvas.draw_idle()
        self.fig.canvas.flush_events()
