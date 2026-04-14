from __future__ import annotations

import pygame

from src.ui.map_editor import MapEditor


class EventHandler:
    def __init__(self, editor: MapEditor) -> None:
        self.editor = editor
        self.running = True
        self.paused = False

    def process(self, sdk) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_SPACE:
                    self.paused = not self.paused
                elif event.key == pygame.K_e:
                    self.editor.toggle_edit_mode()
                elif event.key in (pygame.K_1, pygame.K_2, pygame.K_3):
                    self.editor.set_mode({pygame.K_1: 1, pygame.K_2: 2, pygame.K_3: 3}[event.key])
            elif event.type == pygame.MOUSEBUTTONDOWN:
                grid_pixel_width = sdk.config.grid.width * sdk.config.ui.cell_size
                if event.pos[0] < grid_pixel_width:
                    cell_size = sdk.config.ui.cell_size
                    self.editor.handle_click(sdk, (event.pos[0] // cell_size, event.pos[1] // cell_size), event.button)
