# Product Requirements Document (PRD)

## Product Vision

Build a professional Smart City 2D drone delivery simulator where a tabular RL agent learns and visualizes an optimal route from start A to goal B in real time.

## Copyright

All rights reserved to Dr. Segal Yoram ©.

## Functional Requirements

1. Environment
	- Configurable grid map with start point A and goal point B.
	- Obstacle support for:
	  - Buildings (gray): blocked cells, collision penalty, agent stays in previous cell.
	  - Traps (red): terminal negative outcome with reward `-100`.
	  - Side winds (blue): non-terminal cells applying vector force after movement.
	- Wind rule example: moving right into a north-wind cell produces diagonal up-right displacement when legal.
2. Learning
	- Q-Table based learning with epsilon-greedy action policy.
	- Hyperparameters: learning rate, gamma, epsilon, epsilon decay, epsilon minimum.
	- Multi-episode training with epsilon decay and live policy updates.
3. GUI
	- Pygame-based visual map editor with keyboard brush selection:
	  - `1` building, `2` trap, `3` wind.
	- Visual overlays on the grid:
	  - Policy arrows (greedy action per cell).
	  - Q-value heatmap (intensity based on max Q-value per state).
	  - Real-time best path from A to B (distinct yellow line).
4. SDK
	- SDK-first architecture where UI calls `SimulationSDK` only.
	- UI must not contain RL update logic or transition rules.
5. Analytics Dashboard
	- Right-side DroneRL dashboard showing:
	  - Episode number
	  - Total reward (latest)
	  - Epsilon
	  - Steps in latest episode
	  - Goal success rate
	- Embedded live reward-history plot in the side panel.
	- Optional external statistics window (if matplotlib is installed).

## Non-Functional Requirements

- Modular code split into `src/core`, `src/sdk`, and `src/ui`.
- No source file should exceed 150 lines (V3 submission rule).
- Configuration-driven behavior from `.toml` file for grid, rewards, learning, wind vector, and training loop values.
- Reproducibility via fixed RNG seed.
- Readability and maintainability through typed code and docstrings.

## Acceptance Criteria

- User can edit map and run training via GUI.
- Agent can reach B in a meaningful percentage of episodes on simple maps.
- Policy arrows, Q-value heatmap, and best-path overlay update in real time.
- Right-side dashboard shows live metrics and reward convergence plot.
- Documentation package (`PRD`, `PLAN`, `TODO`) is complete.
