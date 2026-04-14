from __future__ import annotations


class MapEditor:
    def __init__(self) -> None:
        self.mode = "building"
        self.edit_mode = True

    def set_mode(self, key: int) -> None:
        self.mode = {1: "building", 2: "trap", 3: "wind"}.get(key, self.mode)

    def toggle_edit_mode(self) -> None:
        self.edit_mode = not self.edit_mode

    def handle_click(self, sdk, pos: tuple[int, int], button: int) -> None:
        if not self.edit_mode:
            return

        x, y = pos
        if button == 1:
            sdk.update_map(x, y, self.mode)
        elif button == 3:
            sdk.update_map(x, y, None)
