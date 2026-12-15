"""ค้นหาเส้นทางสั้นสุดในเขาวงกตด้วย BFS"""

from collections import deque

from mazegen.maze import Maze

_LETTERS: dict[str, str] = {
    "top": "N",
    "right": "E",
    "bottom": "S",
    "left": "W",
}

_Parent = dict[tuple[int, int], tuple[tuple[int, int], str] | None]


def _reconstruct(
    parent: _Parent, goal: tuple[int, int]
) -> tuple[str, _Parent]:
    """สร้างข้อความเส้นทางจาก ENTRY ไป EXIT จาก parent map"""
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
    exit_pos: tuple[int, int],
) -> tuple[str, _Parent] | None:
    """คืนค่าเส้นทางสั้นสุดและ parent map หรือ None ถ้าไปไม่ถึง

    พิกัดใช้รูปแบบ (x, y) / (col, row) และเส้นทางใช้ตัวอักษร N, E, S, W
    """
    start = (entry[1], entry[0])
    goal = (exit_pos[1], exit_pos[0])

    if not (0 <= start[0] < maze.height and 0 <= start[1] < maze.width):
        return None
    if not (0 <= goal[0] < maze.height and 0 <= goal[1] < maze.width):
        return None
    if start == goal:
        parent: _Parent = {start: None}
        return ("", parent)

    queue: deque[tuple[int, int]] = deque([start])
    visited: set[tuple[int, int]] = {start}
    parent = {start: None}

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


def path_cells(
    parent: _Parent, goal: tuple[int, int]
) -> list[tuple[int, int]]:
    """ย้อน parent map จากจุดเป้าหมายกลับมา

    คืนค่าตำแหน่ง (col, row) เรียงจากทางเข้าไปทางออก
    """
    cells: list[tuple[int, int]] = []
    current: tuple[int, int] | None = goal
    while current is not None:
        row, col = current
        cells.append((col, row))
        step = parent[current]
        current = step[0] if step else None
    cells.reverse()
    return cells
