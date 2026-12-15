# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  maze.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: nsomjaip <nsomjaip@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/11/28 11:59:14 by nsomjaip        #+#    #+#               #
#  Updated: 2026/12/02 17:21:35 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

"""โครงสร้างข้อมูลเขาวงกตและการจัดการกำแพง"""

import typing


class Maze:
    """เขาวงกตแบบกริด เก็บข้อมูล cell กำแพง และ config"""

    OPPOSITE: dict[str, str] = {
        "top": "bottom",
        "bottom": "top",
        "left": "right",
        "right": "left",
    }

    class Cell:
        """cell หนึ่งช่องในเขาวงกตที่มีกำแพง 4 ด้าน"""

        def __init__(self, row: int, col: int) -> None:
            """สร้าง cell ที่ปิดกำแพงครบและยังไม่ถูกเยี่ยมชม"""
            self.row = row
            self.col = col
            self.walls: dict[str, bool] = {
                "top": True,
                "bottom": True,
                "left": True,
                "right": True,
            }
            self.visited = False
            self.is_it42: bool = False

    def __init__(self, data: dict[str, typing.Any]) -> None:
        """สร้างกริดเขาวงกตเปล่าจากข้อมูล config"""
        self.config: dict[str, typing.Any] = data
        self.height: int = data["height"]
        self.width: int = data["width"]
        if self.height <= 0 or self.width <= 0:
            raise ValueError("Maze height and width must be positive")
        self.grid: list[list[Maze.Cell]] = [
            [Maze.Cell(r, c) for c in range(self.width)]
            for r in range(self.height)
        ]

    def remove_wall(self, cur: Cell, next_cell: Cell, direction: str) -> None:
        """ลบกำแพงระหว่างสอง cell ที่ติดกัน"""
        cur.walls[direction] = False
        next_cell.walls[self.OPPOSITE[direction]] = False

    def get_neighbors(self, row: int, col: int) -> list[tuple[Cell, str]]:
        """คืนค่า cell ข้างเคียงที่อยู่ในกริดพร้อมทิศทาง"""
        neighbors: list[tuple[Maze.Cell, str]] = []
        if row > 0:
            neighbors.append((self.grid[row - 1][col], "top"))
        if row < self.height - 1:
            neighbors.append((self.grid[row + 1][col], "bottom"))
        if col > 0:
            neighbors.append((self.grid[row][col - 1], "left"))
        if col < self.width - 1:
            neighbors.append((self.grid[row][col + 1], "right"))
        return neighbors

    def get_open_neighbors(self, row: int, col: int) -> list[tuple[Cell, str]]:
        """คืนค่า cell ข้างเคียงที่เดินถึงได้ (ไม่มีกำแพงและไม่ใช่ 42)"""
        cur = self.grid[row][col]
        return [
            (cell, direction)
            for cell, direction in self.get_neighbors(row, col)
            if not cur.walls[direction]
            if not cell.is_it42
        ]

    def get_not_open_neighbors(
        self,
        row: int,
        col: int,
    ) -> list[tuple[Cell, str]]:
        """คืนค่า cell ข้างเคียงที่ยังมีกำแพงกั้นและไม่ใช่ 42"""
        cur = self.grid[row][col]
        return [
            (cell, direction)
            for cell, direction in self.get_neighbors(row, col)
            if cur.walls[direction]
            if not cell.is_it42
        ]

    def reset_visited(self) -> None:
        """ล้างสถานะ visited ของทุก cell"""
        for row in self.grid:
            for cell in row:
                cell.visited = False
