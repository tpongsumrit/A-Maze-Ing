# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ascii_display.py                                  :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: nsomjaip <nsomjaip@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/09 01:25:35 by nsomjaip        #+#    #+#               #
#  Updated: 2026/12/09 04:22:38 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from mazegen.maze import Maze


def path_to_positions(entry: tuple[int, int],
                      path_str: str) -> list[tuple[int, int]]:
    col, row = entry
    position: list[tuple[int, int]] = [(row, col)]
    for c in path_str:
        if c == 'N':
            row -= 1
        if c == 'S':
            row += 1
        if c == 'W':
            col -= 1
        if c == 'E':
            col += 1
        position.append((row, col))
    return position


def render(maze: Maze, positions: list[tuple[int, int]]) -> str:
    # เราจะแปลง list เป็น set เพราะอยากให้ทำงานได้เร็วกว่า
    # ถึงแม้ list กับ set จะคล้ายกันแต่ list เก็บแบบเรียง
    # แต่ set จะแปลงเป็น Hash ซึ่งถ้าข้อมูลHash เหมือนกันมันจะไปถึงทันทีเลย
    # ไม่ต้องเสียเวลาเหมือน list เพราะ list ต้องไล่จนกว่าจะเจอ
    set_position = set(positions)
    lines: list[str] = []

    for row_cells in maze.grid:
        # บรรทัดกำแพงบน: เริ่มด้วย "+"
        # แล้วทุกเซลล์ใส่กำแพงบน 1 ตัวและตามด้วย "+"
        top_line = "+"
        for cell in row_cells:
            top_line += "-" if cell.walls["top"] else " "
            top_line += "+"
        lines.append(top_line)

        # บรรทัดเนื้อเซลล์: กำแพงซ้ายของเซลล์แรก
        # + (สัญลักษณ์ + กำแพงขวา) ทุกเซลล์
        cell_line = ""
        for cell in row_cells:
            if cell.is_it42:
                symbol = "#"
            elif (cell.row, cell.col) in set_position:
                symbol = "*"
            else:
                symbol = " "
            cell_line += "|" if cell.walls["left"] else " "
            cell_line += symbol
        # ปิดท้ายด้วยกำแพงขวาของเซลล์สุดท้ายในแถว
        if row_cells:
            cell_line += "|" if row_cells[-1].walls["right"] else " "
        lines.append(cell_line)

    # บรรทัดกำแพงล่างสุด ใช้กำแพงล่างของแถวสุดท้าย (วิธีเดียวกับกำแพงบน)
    if maze.height > 0:
        last_row = maze.grid[maze.height - 1]
        bottom_line = "+"
        for cell in last_row:
            bottom_line += "-" if cell.walls["bottom"] else " "
            bottom_line += "+"
        lines.append(bottom_line)

    return "\n".join(lines)


def ascii_display(
    maze: Maze,
    entry: tuple[int, int],
    exit_pos: tuple[int, int],
    path_str: str,
) -> None:
    """พิมพ์ Maze แบบ ASCII พร้อม path ที่ solve เสร็จแล้ว (ภาพนิ่ง)."""
    positions = path_to_positions(entry, path_str)
    print(render(maze, positions))
