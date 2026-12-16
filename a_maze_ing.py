"""จุดเริ่มต้นของโปรแกรม A-Maze-ing

อ่านไฟล์ config สร้างเขาวงกต เขียนไฟล์ผลลัพธ์ และเปิดหน้าจอแสดงผล
"""

import sys

from mazegen.maze import Maze
from mazegen.maze_generator import MazeGenerator
from utils.bfs_solver import path_cells, solve
from utils.config_parser import build_config, parse_lines
from utils.mlx_display import MlxDisplay


def main() -> None:
    """รันโปรแกรมสร้างเขาวงกตจาก command line"""
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt")
        return

    content = openfile(sys.argv[1])
    if content is None:
        return

    maze_detail = parse_lines(content)
    if maze_detail is None:
        return

    params = build_config(maze_detail)
    if params is None:
        return

    try:
        generator = MazeGenerator(dict(params))
        maze = generator.generate(params["algorithm"])
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return

    entry = params["entry"]
    exit_pos = params["exit"]
    result = solve(maze, entry, exit_pos)
    if result is None:
        print("Error: no path from ENTRY to EXIT", file=sys.stderr)
        return
    path, location = result

    filename = params["output_file"]
    try:
        write_output(maze, entry, exit_pos, path, filename)
    except OSError as exc:
        print(f"Error: cannot write '{filename}': {exc}", file=sys.stderr)
        return

    cells = path_cells(location, (exit_pos[1], exit_pos[0]))

    # mlx = MlxDisplay(maze)
    # mlx.run(entry, exit_pos, cells)


def openfile(path: str) -> str | None:
    """อ่านไฟล์และคืนค่าเนื้อหา ถ้าอ่านไม่ได้ให้คืน None"""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return handle.read()
    except OSError as exc:
        print(f"Error: cannot open '{path}': {exc}", file=sys.stderr)
        return None


def write_output(
    maze: Maze,
    entry: tuple[int, int],
    exit_pos: tuple[int, int],
    path: str,
    filename: str,
) -> None:
    """เขียนเขาวงกต พิกัดเข้า/ออก และเส้นทางลงไฟล์"""
    wall_bits = (("top", 1), ("right", 2), ("bottom", 4), ("left", 8))

    with open(filename, "w", encoding="ascii", newline="\n") as output:
        for row in maze.grid:
            digits = []
            for cell in row:
                mask = sum(bit for wall, bit in wall_bits if cell.walls[wall])
                digits.append(f"{mask:X}")
            output.write("".join(digits) + "\n")

        output.write(f"\n{entry[0]},{entry[1]}\n")
        output.write(f"{exit_pos[0]},{exit_pos[1]}\n")
        output.write(f"{path}\n")


if __name__ == "__main__":
    main()
