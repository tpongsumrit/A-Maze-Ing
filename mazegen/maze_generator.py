# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  maze_generator.py                                 :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: nsomjaip <nsomjaip@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/11/28 16:51:01 by nsomjaip        #+#    #+#               #
#  Updated: 2026/12/09 00:08:52 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

"""อัลกอริทึมและตัวควบคุมการสร้างเขาวงกต"""

import random
import typing

from .huntandkill_algorithm import huntandkill
from .kruskal_algorithm import kruskal_algorithm
from .maze import Maze


class Pattern42:
    """พิกัดของลาย "42" ที่จะแสดงในเขาวงกต"""

    PATTERN: list[tuple[int, int]] = [
        (0, 0), (0, 4), (0, 5), (0, 6),
        (1, 0), (1, 6),
        (2, 0), (2, 1), (2, 2), (2, 4), (2, 5), (2, 6),
        (3, 2), (3, 4),
        (4, 2), (4, 4), (4, 5), (4, 6),
    ]


class Algolist:
    """รายชื่ออัลกอริทึมที่รองรับ"""

    ALGO_LIST: list[str] = ["huntandkill", "kruskal"]


class MazeGenerator:
    """สร้างเขาวงกตจากข้อมูล config ที่ตรวจสอบแล้ว"""

    def __init__(self, data: dict[str, typing.Any]) -> None:
        """เก็บค่า config สำหรับการสร้างเขาวงกต"""
        self.data = data

    def check_size(self) -> bool:
        """คืนค่า True เมื่อเขาวงกตใหญ่พอสำหรับลาย 42"""
        return self.maze.height >= 7 and self.maze.width >= 9

    def place_42(self) -> None:
        """ทำเครื่องหมาย cell ลาย 42 ตรงกลางให้เป็นบล็อกปิด"""
        start_r = (self.maze.height - 5) // 2
        start_c = (self.maze.width - 7) // 2

        pattern_coords = {
            (col + start_c, row + start_r) for row, col in Pattern42.PATTERN
        }

        entry = tuple(self.data["entry"]) if "entry" in self.data else None
        exit_pos = tuple(self.data["exit"]) if "exit" in self.data else None
        if entry in pattern_coords or exit_pos in pattern_coords:
            raise ValueError("Entry or exit cannot be inside the 42 pattern")
        for row, col in Pattern42.PATTERN:
            self.maze.grid[row + start_r][col + start_c].is_it42 = True

    def generate(self, algo_name: str) -> Maze:
        """สร้างและคืนค่าเขาวงกตด้วยอัลกอริทึมที่เลือก"""
        # เราจะเช็คก่อนเลยว่ามีAlgo นี้ไหมถ้าไม่มีให้raise
        if algo_name not in Algolist.ALGO_LIST:
            raise ValueError(f"Unknown algorithm: {algo_name}")

        # สร้าง Maze
        self.maze = Maze(self.data)

        # ถ้า Size เริ่มต้นน้อยกว่าที่จะทำเลข 42 ให้ Raise
        if not self.check_size():
            raise ValueError("Size is small: Minimum = 9 * 7")

        # สร้างเลข42 ในmaze
        self.place_42()

        # รับ seed จากconfig ถ้าไม่มีจะได้ None และทับค่าด้วยการRandomเอง
        rng = random.Random(self.data.get("seed"))
        if rng is None:
            rng = random.Random()

        # check Algo ว่าควรgenด้วยอะไร
        if algo_name == "huntandkill":
            huntandkill(self.maze, rng)
        if algo_name == "kruskal":
            kruskal_algorithm(self.maze, rng)

        # ถ้าConfig เป็น perfect ก็คือเสร็จแล้วแต่ถ้าไม่ก็ระเบิดทางตัน
        if not self.maze.config.get("perfect", True):
            self.bomb_deadend(rng)

        # Reset visit เพื่อให้ทางSolverไปใช้ต่อ
        self.maze.reset_visited()

        return self.maze

    def find_deadend(self) -> list[Maze.Cell]:
        """คืนค่า cell ทางตัน (มีกำแพง 3 ด้าน) ที่ไม่ใช่ส่วนของ 42"""
        # เราจะทำการหาทางตันโดยหลักการแล้วทางตันจะเป็นทางที่มีwall3
        # และห้ามไปยุ่งกับcell ที่เซตเป็นเลข42
        deadend_cell: list[Maze.Cell] = []
        for row in self.maze.grid:
            for cell in row:
                if sum(cell.walls.values()) == 3 and not cell.is_it42:
                    deadend_cell.append(cell)
        return deadend_cell

    def is_open_3x3(self, r0: int, c0: int) -> bool:
        """คืนค่า True เมื่อบล็อก 3x3 ไม่มีกำแพงด้านใน"""
        # เช็คกำแพงแนวตั้ง (right/left) ทั้ง 3 แถว
        # แต่ละแถวมีรอยต่อ 2 จุด: right ของ col c0, c0+1
        # และ left ของ col c0+1, c0+2 (ฝั่งตรงข้ามของกำแพงเดียวกัน)
        # ถ้าเจอกำแพงคั่นกลางบล็อก ให้ return False
        for row in range(r0, r0 + 3):
            for col in range(c0, c0 + 2):
                if (
                    self.maze.grid[row][col].walls["right"]
                    or self.maze.grid[row][col + 1].walls["left"]
                ):
                    return False
        # เช็คกำแพงแนวนอน (bottom/top) ทั้ง 3 คอลัมน์
        # แต่ละคอลัมน์มีรอยต่อ 2 จุด: bottom ของ row r0, r0+1
        # และ top ของ row r0+1, r0+2 (ฝั่งตรงข้ามของกำแพงเดียวกัน)
        # ถ้าเจอกำแพงคั่นกลางบล็อก ให้ return False
        for row in range(r0, r0 + 2):
            for col in range(c0, c0 + 3):
                if (
                    self.maze.grid[row][col].walls["bottom"]
                    or self.maze.grid[row + 1][col].walls["top"]
                ):
                    return False
        return True

    def has_open_3x3_around(self, row: int, col: int) -> bool:
        """คืนค่า True ถ้าการเปิดกำแพงใกล้ cell นี้ทำให้เกิดพื้นที่โล่ง 3x3"""
        # หาบล็อก 3x3 ทุกแบบที่ครอบ cell (row, col) อยู่
        # max(0, ...) กัน index ติดลบ (ขอบบน/ซ้าย)
        # row - 2 เพราะบล็อกที่เริ่มเหนือ cell ได้สูงสุด 2 แถว
        # min(..., row) เพราะ r0 ต้องไม่เกิน row ไม่งั้นบล็อกไม่คลุม cell
        # min(height - 3, ...) เพราะ r0 + 2 ต้องไม่เกิน height - 1
        # + 1 เพราะ range ไม่รวมปลาย (ต้องการให้ r0 = row ด้วย)
        top_rows = range(max(0, row - 2), min(self.maze.height - 3, row) + 1)
        left_cols = range(max(0, col - 2), min(self.maze.width - 3, col) + 1)
        for r0 in top_rows:
            for c0 in left_cols:
                if self.is_open_3x3(r0, c0):
                    return True
        return False

    def bomb_deadend(self, rng: random.Random) -> None:
        """เปิดทางตันโดยหลีกเลี่ยงการสร้างห้องโล่ง 3x3"""
        deadend: list[Maze.Cell] = self.find_deadend()
        for cell in deadend:
            # เพราะมีเคสที่ตอนแรกเป็นทางตันแต่มีตัวอื่นที่แก้แล้วเราเลยcheckอีกรอบ
            if sum(cell.walls.values()) == 3:
                wall = self.maze.get_not_open_neighbors(cell.row, cell.col)
                if wall:
                    rng.shuffle(wall)
                    # shuf เพราะไม่อยากBias ให้เอาแต่ตัวด้านบนก่อน
                    for neighbor, direction in wall:
                        self.maze.remove_wall(cell, neighbor, direction)
                        if self.has_open_3x3_around(cell.row, cell.col):
                            # Undo removal if it opens a 3x3 room.
                            cell.walls[direction] = True
                            neighbor.walls[Maze.OPPOSITE[direction]] = True
                        else:
                            break
