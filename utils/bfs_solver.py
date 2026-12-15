from collections import deque

from mazegen.maze import Maze

_LETTERS: dict[str, str] = {
    "top": "N",
    "right": "E",
    "bottom": "S",
    "left": "W",
}

_Parent = dict[tuple[int, int], tuple[tuple[int, int], str] | None]


def _reconstruct(parent: _Parent, goal: tuple[int, int]) -> tuple[str, _Parent]:
    moves: list[str] = []
    current = goal
    while True:
        step = parent[current]
        if step is None:
            break
        previous, letter = step
        moves.append(letter)
        current = previous
    moves.reverse()
    return ("".join(moves), parent)


def solve(
    maze: Maze,
    entry: tuple[int, int],
    exit: tuple[int, int],
) -> str | None:
    start = (entry[1], entry[0])
    goal = (exit[1], exit[0])

    if not (0 <= start[0] < maze.height and 0 <= start[1] < maze.width):
        return None
    if not (0 <= goal[0] < maze.height and 0 <= goal[1] < maze.width):
        return None
    if start == goal:
        return ""

    queue: deque[tuple[int, int]] = deque([start])
    visited: set[tuple[int, int]] = {start}
    parent: _Parent = {start: None}

    while queue:
        row, col = queue.popleft()
        for cell, wall in maze.get_open_neighbors(row, col):
            nxt = (cell.row, cell.col)
            if nxt in visited:
                continue
            visited.add(nxt)
            parent[nxt] = ((row, col), _LETTERS[wall])
            if nxt == goal:
                return _reconstruct(parent, goal)
            queue.append(nxt)

    return None
