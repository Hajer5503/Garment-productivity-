"""Small demonstration of slope-aware A* search."""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from pathfinding import astar_with_slope  # noqa: E402  (import after sys.path tweak)


def slope_penalty(slope: float, elevation_diff: float, horizontal_distance: float) -> float:
    """Custom slope penalty.

    - Moderate uphill slopes (< 0.5 rise/run) incur little extra cost.
    - Steep ascents receive quadratic penalties.
    - Downhill slopes are slightly penalized to discourage risky descents.
    """

    uphill_threshold = 0.5
    downhill_threshold = -0.8

    penalty = max(0.0, slope - uphill_threshold) ** 2 * 3.0
    penalty += max(0.0, downhill_threshold - slope) ** 2 * 1.5

    # Encourage keeping elevation loss small relative to the travelled distance.
    grade_ratio = abs(elevation_diff) / max(horizontal_distance, 1e-6)
    penalty += grade_ratio * 0.1
    return penalty


def main() -> None:
    # Simple 6x6 elevation grid (in meters).
    elevation_map = [
        [0, 0, 0, 0, 0, 0],
        [0, 2, 4, 6, 8, 10],
        [0, 2, 4, 4, 4, 10],
        [0, 2, 3, 3, 3, 9],
        [0, 1, 1, 2, 3, 8],
        [0, 0, 0, 1, 2, 3],
    ]

    start = (0, 0)
    goal = (5, 5)

    result = astar_with_slope(
        elevation_map,
        start,
        goal,
        slope_cost_fn=slope_penalty,
        allow_diagonal=True,
    )

    print("Path:", result.path)
    print("Cost:", round(result.path_cost, 2))
    print("Explored nodes:", result.explored_nodes)


if __name__ == "__main__":
    main()
