# Implementation Plan

## Methodology

Vibe Coding workflow:
- Define intent and requirements from assignment.
- Implement in short, testable increments.
- Validate behavior continuously through runnable slices.
- Keep artifacts synchronized (`PRD`, `PLAN`, `TODO`).
- Enforce V3 constraints: modular design, SDK-first UI integration, and max file length of 150 lines.

## Phase 1: Configuration and Core Environment

- Add `config/simulation.toml` for grid, rewards, RL hyperparameters, and wind vector.
- Load config via `src/core/config.py` with typed sections.
- Define state `(x, y)` and actions `(up/down/left/right)`.
- Implement reward model and terminal conditions.
- Build editable obstacle model (buildings, traps, winds).
- Implement wind-vector transition that can produce diagonal movement.

## Phase 2: Learning Engine and SDK

- Implement Q-table with epsilon-greedy policy.
- Add TD update rule and episode training loop.
- Add epsilon decay, epsilon floor, and reproducible seed behavior.
- Expose SDK APIs for:
	- Grid cells + heat values
	- Policy arrows
	- Best path
	- Dashboard metrics
	- Reward history for plotting

## Phase 3: GUI Overlays and Dashboard

- Build Pygame map editor and event handler in `src/ui`.
- Draw policy arrows and best path on the grid.
- Add Q-value heatmap coloring by maximum state value.
- Add right-side DroneRL dashboard with live metrics and reward history plot.
- Keep optional external statistics window for richer analysis.
- Ensure map edits propagate instantly to displayed policy.

## Phase 4: Hardening and Submission Readiness

- Verify imports and cross-module API stability.
- Review parameter validation and edge cases.
- Verify each file remains below 150 lines.
- Keep docs aligned with implementation details.
