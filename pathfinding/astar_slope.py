"""A* implementation that accounts for slope-aware movement costs."""

from __future__ import annotations

import heapq
import math
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Sequence, Tuple

Coordinate = Tuple[int, int]
ElevationMap = Sequence[Sequence[float]]
SlopeCostFn = Callable[[float, float, float], float]


@dataclass
class PathResult:
    """Container for the resulting path metadata."""

    path: List[Coordinate]
    path_cost: float
    explored_nodes: int


def default_slope_cost(slope: float, elevation_diff: float, horizontal_distance: float) -> float:
    """Default slope penalty used when no custom function is provided.

    The function mildly penalizes downhill moves (to avoid cliffs) and strongly
    penalizes uphill moves. The penalty grows non-linearly with the slope to
    reflect the increased effort of steep climbs.
    """

    uphill_penalty = max(0.0, elevation_diff) * 0.6
    downhill_penalty = max(0.0, -elevation_diff) * 0.2
    slope_penalty = abs(slope) * 0.4
    return uphill_penalty + downhill_penalty + slope_penalty


def astar_with_slope(
    elevation_map: ElevationMap,
    start: Coordinate,
    goal: Coordinate,
    *,
    slope_cost_fn: Optional[SlopeCostFn] = None,
    allow_diagonal: bool = False,
) -> PathResult:
    """Compute the shortest path using A* while accounting for slope effort.

    Args:
        elevation_map: 2D grid describing elevation (same units throughout).
        start: (row, col) coordinate representing the starting cell.
        goal: (row, col) coordinate representing the destination cell.
        slope_cost_fn: Optional callable taking (slope, elevation_diff, distance)
            and returning an additional non-negative cost. If omitted,
            :func:`default_slope_cost` is used.
        allow_diagonal: When True, diagonal movements are permitted (cost sqrt(2)).

    Returns:
        PathResult containing the optimal path, its total cost, and the number
        of explored nodes.

    Raises:
        ValueError: If the elevation map is empty or coordinates fall outside
        the map bounds.
    """

    if not elevation_map or not elevation_map[0]:
        raise ValueError("Elevation map must be a non-empty 2D array.")

    rows = len(elevation_map)
    cols = len(elevation_map[0])
    if any(len(row) != cols for row in elevation_map):
        raise ValueError("Elevation map rows must all share the same length.")

    def valid(coord: Coordinate) -> bool:
        r, c = coord
        return 0 <= r < rows and 0 <= c < cols

    if not valid(start):
        raise ValueError(f"Start coordinate {start} is outside the map.")
    if not valid(goal):
        raise ValueError(f"Goal coordinate {goal} is outside the map.")

    slope_cost_fn = slope_cost_fn or default_slope_cost

    directions: Tuple[Tuple[int, int, float], ...]
    if allow_diagonal:
        directions = (
            (1, 0, 1.0),
            (-1, 0, 1.0),
            (0, 1, 1.0),
            (0, -1, 1.0),
            (1, 1, math.sqrt(2)),
            (1, -1, math.sqrt(2)),
            (-1, 1, math.sqrt(2)),
            (-1, -1, math.sqrt(2)),
        )
    else:
        directions = ((1, 0, 1.0), (-1, 0, 1.0), (0, 1, 1.0), (0, -1, 1.0))

    def heuristic(a: Coordinate, b: Coordinate) -> float:
        return math.hypot(b[0] - a[0], b[1] - a[1])

    def reconstruct_path(
        parents: Dict[Coordinate, Coordinate], current: Coordinate
    ) -> List[Coordinate]:
        path: List[Coordinate] = [current]
        while current in parents:
            current = parents[current]
            path.append(current)
        path.reverse()
        return path

    open_set: List[Tuple[float, float, Coordinate]] = []
    heapq.heappush(open_set, (heuristic(start, goal), 0.0, start))

    parents: Dict[Coordinate, Coordinate] = {}
    g_score: Dict[Coordinate, float] = {start: 0.0}
    explored_nodes = 0

    while open_set:
        _, current_cost, current = heapq.heappop(open_set)
        explored_nodes += 1

        if current == goal:
            path = reconstruct_path(parents, current)
            return PathResult(path=path, path_cost=current_cost, explored_nodes=explored_nodes)

        if current_cost > g_score.get(current, math.inf):
            # Outdated queue entry.
            continue

        current_height = elevation_map[current[0]][current[1]]

        for dr, dc, distance in directions:
            neighbor = (current[0] + dr, current[1] + dc)
            if not valid(neighbor):
                continue

            neighbor_height = elevation_map[neighbor[0]][neighbor[1]]
            elevation_diff = neighbor_height - current_height
            slope = elevation_diff / distance if distance else 0.0
            penalty = slope_cost_fn(slope, elevation_diff, distance)
            if penalty < 0:
                raise ValueError("Slope cost function must return non-negative penalties.")

            tentative_cost = current_cost + distance + penalty
            if tentative_cost < g_score.get(neighbor, math.inf):
                parents[neighbor] = current
                g_score[neighbor] = tentative_cost
                priority = tentative_cost + heuristic(neighbor, goal)
                heapq.heappush(open_set, (priority, tentative_cost, neighbor))

    raise ValueError("Goal is unreachable from the given start position.")
