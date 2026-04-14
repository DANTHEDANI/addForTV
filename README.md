# Drone Pathfinder

2D drone pathfinding simulator with Q-learning, real-time map editing, policy arrows, Q-value heatmap, and live convergence telemetry.

All rights reserved to Dr. Segal Yoram ©.

## Structure

- `src/core/`: environment and Q-learning agent
- `src/sdk/`: single interface layer for the UI
- `src/ui/`: renderer, event handler, map editor, statistics window
- `main.py`: application entrypoint
- `docs/`: PRD, plan, and todo tracking

## Controls

- `1`: place gray building cells
- `2`: place red trap cells
- `3`: place blue wind cells
- `E`: toggle edit mode on or off
- Left mouse: place selected object
- Right mouse: erase object
- `Space`: pause or resume learning
- `Esc`: exit

## Run

```bash
uv sync
uv run python main.py
```

Fallback (if `uv` is unavailable):

```bash
pip install -e .
python main.py
```

## Notes

- The UI uses Pygame.
- `config/settings.toml` controls grid, rewards, learning rates, and wind vector.
- The right panel includes live dashboard metrics and reward graph.
- The optional statistics window uses Matplotlib when available.
- Policy arrows and best path are updated from the live Q-table.
