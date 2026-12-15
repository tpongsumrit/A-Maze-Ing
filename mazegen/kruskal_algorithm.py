# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  kruskal_algorithm.py                              :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: nsomjaip <nsomjaip@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/08 00:57:08 by nsomjaip        #+#    #+#               #
#  Updated: 2026/12/09 04:26:00 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

"""อัลกอริทึม Kruskal สำหรับสร้างเขาวงกต"""

import random

from .maze import Maze


class UnionFind:
    """โครงสร้าง Disjoint-set ที่ใช้ในอัลกอริทึม Kruskal"""

    def __init__(self, num_cell: int) -> None:
        """สร้างเซตเริ่มต้นให้แต่ละ cell"""
        # สร้าง list = 0 - numcell-1
        self.parent: list[int] = list(range(num_cell))

    def find(self, index: int) -> int:
        """คืนค่า root ของ index ที่กำหนด"""
        # เราทำแบบนี้เพราะตอนแรก index กับ ค่าของindex
        # จะตรงกันแต่หลังใช้ union
        # มันจะไม่ตรงกันแต่มันจะพาเราไปหา root ของมันได้
        current = index
        while current != self.parent[current]:
            current = self.parent[current]
        return current

    def union(self, index_a: int, index_b: int) -> None:
        """รวมสองเซตเข้าด้วยกันถ้ายังไม่อยู่เซตเดียวกัน"""
        root_a = self.find(index_a)
        root_b = self.find(index_b)
        if root_a != root_b:
            self.parent[root_a] = root_b


def cal_index(maze_width: int, cell: Maze.Cell) -> int:
    """แปลงตำแหน่ง cell ในเขาวงกตเป็น index แบบเส้นตรง"""
    return maze_width * cell.row + cell.col


def kruskal_algorithm(maze: Maze, rng: random.Random) -> None:
    """สร้างทางเดินในเขาวงกตด้วยอัลกอริทึม Kruskal แบบสุ่ม"""
    num_cell = maze.height * maze.width
    walls_list: list[tuple[Maze.Cell, Maze.Cell, str]] = []
    union_find: UnionFind = UnionFind(num_cell)
    for row in maze.grid:
        for cell in row:
            if cell.is_it42:
                continue
            if cell.col + 1 < maze.width:
                neighbor = maze.grid[cell.row][cell.col + 1]
                if not neighbor.is_it42:
                    walls_list.append((cell, neighbor, "right"))
            if cell.row + 1 < maze.height:
                neighbor = maze.grid[cell.row + 1][cell.col]
                if not neighbor.is_it42:
                    walls_list.append((cell, neighbor, "bottom"))
    rng.shuffle(walls_list)
    for cell_a, cell_b, direction in walls_list:
        index_a = union_find.find(cal_index(maze.width, cell_a))
        index_b = union_find.find(cal_index(maze.width, cell_b))
        if index_a == index_b:
            continue
        maze.remove_wall(cell_a, cell_b, direction)
        union_find.union(index_a, index_b)
