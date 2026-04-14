from __future__ import annotations

import pygame

from src.sdk import SimulationSDK
from src.ui.event_handler import EventHandler
from src.ui.map_editor import MapEditor
from src.ui.renderer import Renderer
from src.ui.stats_window import StatsWindow


class SimulationApp:
    def __init__(self) -> None:
        pygame.init()
        self.sdk = SimulationSDK()
        width = (self.sdk.config.grid.width * self.sdk.config.ui.cell_size) + self.sdk.config.ui.panel_width
        height = self.sdk.config.ui.window_height
        pygame.display.set_caption("Drone Pathfinder | Dr. Segal Yoram ©")
        self.screen = pygame.display.set_mode((width, height))
        self.editor = MapEditor()
        self.events = EventHandler(self.editor)
        self.renderer = Renderer(self.screen, self.sdk.config.ui.cell_size, self.sdk.config.ui.panel_width)
        self.stats = StatsWindow()

    def run(self) -> None:
        clock = pygame.time.Clock()
        while self.events.running:
            self.events.process(self.sdk)
            if not self.events.paused:
                self.sdk.tick_training()
                metrics = self.sdk.get_dashboard_metrics()
                if metrics.episode % 5 == 0 and metrics.episode > 0:
                    self.stats.update(self.sdk.history)

            arrows = self.sdk.get_policy_arrows()
            best_path = self.sdk.get_best_path()
            metrics = self.sdk.get_dashboard_metrics()
            rewards = self.sdk.get_reward_history()
            self.renderer.draw(self.sdk, arrows, best_path, metrics, rewards, self.editor.mode, self.editor.edit_mode)
            clock.tick(30)
        pygame.quit()
