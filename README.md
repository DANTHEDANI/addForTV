# Drone Pathfinder

2D drone pathfinding simulator with Q-learning, real-time map editing, policy arrows, and convergence analytics.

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
- Left mouse: place selected object
- Right mouse: erase object
- `Space`: pause or resume learning
- `Esc`: exit

## Run

```bash
pip install -e .
python main.py
```

## Notes

- The UI uses Pygame.
- The statistics window uses Matplotlib.
- Policy arrows and best path are updated from the live Q-table.
