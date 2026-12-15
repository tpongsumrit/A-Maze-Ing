# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  huntandkill.py                                    :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: nsomjaip <nsomjaip@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/11/28 21:50:52 by nsomjaip        #+#    #+#               #
#  Updated: 2026/12/06 21:45:07 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


"""อัลกอริทึม Hunt-and-Kill สำหรับสร้างเขาวงกต"""

import random

from .maze import Maze


def hunt(maze: Maze, rng: random.Random) -> Maze.Cell | None:
    """หา cell ที่ยังไม่ถูกเยี่ยมชมซึ่งติดกับส่วนที่เยี่ยมชมแล้ว"""
    for i in range(maze.height):
        for j in range(maze.width):
            cell = maze.grid[i][j]
            if not cell.visited and not cell.is_it42:
                visited_neighbors: list[tuple[Maze.Cell, str]] = [
                    (neighbor, direction)
                    for neighbor, direction in maze.get_neighbors(i, j)
                    if neighbor.visited and not neighbor.is_it42
                ]
                if visited_neighbors:
                    cur_next, direction = rng.choice(visited_neighbors)
                    maze.remove_wall(cell, cur_next, direction)
                    cell.visited = True
                    return cell
    return None


def get_start_cell(maze: Maze) -> Maze.Cell | None:
    """คืนค่า cell จุดเริ่มต้นจาก config ถ้าใช้งานได้"""
    if "entry" in maze.config:
        x1, y1 = maze.config["entry"]
        if 0 <= y1 < maze.height and 0 <= x1 < maze.width:
            start: Maze.Cell = maze.grid[y1][x1]
            if not start.is_it42:
                return start
    return None


def huntandkill(maze: Maze, rng: random.Random) -> None:
    """สร้างทางเดินในเขาวงกตด้วยอัลกอริทึม Hunt-and-Kill"""
    # อันนี้เดี๋ยวลบออกถ้า config สำเร็จแล้ว
    # เป็นการเอา Cell entry มาเป็นจุดเริ่มต้น
    cur: Maze.Cell | None = get_start_cell(maze)
    while cur is not None:
        # หลักการจะคล้ายๆ bfs โดยจะลูปทำลายกำแพงไปเรื่อยๆจนทางตันก็จะ
        # ไปหาcell ที่ใกล้ที่สุดจากจุดเริ่มต้นที่ยังไม่เคยไปแล้วลูปไปเรื่อยๆ
        while True:
            cur.visited = True
            unvisited_neighbors: list[tuple[Maze.Cell, str]] = [
                (neighbor, direction)
                for neighbor, direction in maze.get_neighbors(cur.row, cur.col)
                if not neighbor.visited and not neighbor.is_it42
            ]
            if unvisited_neighbors:
                cur_next, direction = rng.choice(unvisited_neighbors)
                maze.remove_wall(cur, cur_next, direction)
                cur = cur_next
            else:
                break
        cur = hunt(maze, rng)
