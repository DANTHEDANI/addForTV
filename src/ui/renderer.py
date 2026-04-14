from __future__ import annotations

import pygame

from src.sdk.dashboard import DashboardMetrics


class Renderer:
    def __init__(self, screen: pygame.Surface, cell_size: int, panel_width: int) -> None:
        self.screen = screen
        self.cell = cell_size
        self.panel_width = panel_width
        self.font = pygame.font.SysFont("segoeui", 18)
        self.big = pygame.font.SysFont("segoeui", 22, bold=True)

    def draw(
        self,
        sdk,
        arrows,
        best_path,
        metrics: DashboardMetrics,
        reward_history: list[float],
        editor_mode: str,
        edit_mode: bool,
    ) -> None:
        self.screen.fill((18, 20, 28))
        self._draw_grid(sdk, arrows, best_path)
        self._draw_panel(editor_mode, edit_mode, metrics, reward_history)
        pygame.display.flip()

    def _draw_grid(self, sdk, arrows, best_path) -> None:
        path_set = set(best_path)
        for y, row in enumerate(sdk.get_grid_data()):
            for cell in row:
                x, yv = cell["x"], cell["y"]
                rect = pygame.Rect(x * self.cell, yv * self.cell, self.cell, self.cell)
                kind = cell["kind"]
                heat = cell["heat"]
                color = self._cell_color(kind, heat)
                pygame.draw.rect(self.screen, color, rect)
                pygame.draw.rect(self.screen, (210, 210, 210), rect, 1)
                if (x, yv) in path_set and kind not in {"start", "goal"}:
                    pygame.draw.circle(self.screen, (80, 220, 140), rect.center, 5)
                arrow = arrows[yv][x]
                text = self.font.render(arrow, True, (30, 30, 30))
                self.screen.blit(text, text.get_rect(center=rect.center))
        if len(best_path) > 1:
            centers = [((x * self.cell) + self.cell // 2, (y * self.cell) + self.cell // 2) for x, y in best_path]
            pygame.draw.lines(self.screen, (246, 216, 74), False, centers, 5)
            pygame.draw.lines(self.screen, (255, 246, 176), False, centers, 2)

    def _draw_panel(self, editor_mode: str, edit_mode: bool, metrics: DashboardMetrics, reward_history: list[float]) -> None:
        x0 = self.screen.get_width() - self.panel_width
        pygame.draw.rect(self.screen, (27, 31, 43), pygame.Rect(x0, 0, self.panel_width, self.screen.get_height()))
        lines = [
            "DroneRL Dashboard",
            f"Edit Mode: {'ON' if edit_mode else 'OFF'}",
            f"Mode: {editor_mode}",
            f"Episode: {metrics.episode}",
            f"Total Reward: {metrics.total_reward:.1f}",
            f"Epsilon: {metrics.epsilon:.3f}",
            f"Steps: {metrics.steps}",
            f"Goal Success: {metrics.goal_success_rate * 100:.1f}%",
            "Keys: 1 building  2 trap  3 wind",
            "E: toggle edit mode",
            "Mouse: left add  right remove",
            "Space: pause/resume",
        ]
        for index, line in enumerate(lines):
            surf = self.big.render(line, True, (245, 245, 245) if index == 0 else (220, 220, 220))
            self.screen.blit(surf, (x0 + 12, 12 + index * 24))

        graph = pygame.Rect(x0 + 12, 280, self.panel_width - 24, 180)
        pygame.draw.rect(self.screen, (21, 24, 33), graph)
        pygame.draw.rect(self.screen, (78, 92, 120), graph, 1)
        self._draw_reward_graph(graph, reward_history)

    def _draw_reward_graph(self, area: pygame.Rect, history: list[float]) -> None:
        if len(history) < 2:
            return

        recent = history[-80:]
        low = min(recent)
        high = max(recent)
        span = max(1.0, high - low)
        points: list[tuple[int, int]] = []
        for idx, reward in enumerate(recent):
            px = area.x + int(idx * (area.width - 1) / max(1, len(recent) - 1))
            py = area.bottom - int(((reward - low) / span) * (area.height - 1))
            points.append((px, py))
        pygame.draw.lines(self.screen, (102, 204, 174), False, points, 2)

    def _cell_color(self, kind: str, heat: float) -> tuple[int, int, int]:
        if kind == "building":
            return (130, 130, 130)
        if kind == "trap":
            return (210, 72, 72)
        if kind == "wind":
            return (65, 130, 232)
        if kind == "start":
            return (76, 183, 104)
        if kind == "goal":
            return (240, 199, 72)
        base = 34 + int(170 * heat)
        return (base // 2, base, 70)
