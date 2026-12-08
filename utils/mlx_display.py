# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  mlx_display.py                                    :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: nsomjaip <nsomjaip@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/09 04:30:00 by nsomjaip        #+#    #+#               #
#  Updated: 2026/12/09 04:39:44 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

import typing

from mazegen.maze import Maze
from utils.ascii_display import path_to_positions

import mlx


# ค่าคงที่ของหน้าต่าง MLX / X11 event
_WIN_W = 800
_WIN_H = 600
_TITLE = "A-Maze-Ing"
_EVENT_KEY_PRESS = 2
_EVENT_WINDOW_CLOSE = 33
_MASK_KEY_PRESS = 1
_MASK_NONE = 0
KEY_ESC = 65307


class MlxDisplay:
    """แสดง Maze ในหน้าต่าง MLX พร้อม animation ของ path.

    โครงหลัก:
    - __init__: เก็บ maze / entry / exit / path และคำนวณขนาดเซลล์
    - run:      เปิดหน้าต่าง, ผูก event hook, เข้า mlx_loop
    - draw:     วาดเฟรมปัจจุบันลง image buffer แล้วส่งขึ้นหน้าจอ
    - loop_hook: เพิ่ม step ของ animation ทุก ๆ N frame
    """

    def __init__(
        self,
        maze: Maze,
        entry: tuple[int, int],
        exit_pos: tuple[int, int],
        path_str: str,
        cell_size: int = 32,
    ) -> None:
        self.maze = maze
        self.entry = entry
        self.exit_pos = exit_pos
        self.path_str = path_str
        self.cell_size = cell_size

        # แปลง path string เป็นรายการ (row, col) สำหรับวาดทีละก้าว
        self.positions: list[tuple[int, int]] = path_to_positions(
            entry, path_str
        )
        self.path_set: set[tuple[int, int]] = set(self.positions[:1])

        # สถานะ animation
        self.step: int = 0
        self.frame: int = 0
        self.done: bool = False

        # handle ของ MLX จะถูกสร้างใน run() ครับ
        self._mlx: typing.Any = None
        self._mlx_ptr: typing.Any = None
        self._win_ptr: typing.Any = None
        self._img_ptr: typing.Any = None
        self._img_addr: typing.Any = None
        self._bpp: int = 32
        self._line_len: int = 0

        # ขนาดหน้าต่างตาม maze (อย่างน้อยตามค่าคงที่ด้านบน)
        self._win_w: int = max(_WIN_W, maze.width * cell_size)
        self._win_h: int = max(_WIN_H, maze.height * cell_size + 40)

    def run(self) -> None:
        """เปิดหน้าต่างและเข้า MLX event loop (blocking ครับ)."""
        self._mlx = mlx.Mlx()

        mlx_ptr = self._mlx.mlx_init()
        if mlx_ptr is None:
            raise RuntimeError("mlx_init failed")
        self._mlx_ptr = mlx_ptr

        win_ptr = self._mlx.mlx_new_window(
            mlx_ptr, self._win_w, self._win_h, _TITLE
        )
        if win_ptr is None:
            raise RuntimeError("mlx_new_window failed")
        self._win_ptr = win_ptr

        self._mlx.mlx_hook(
            win_ptr,
            _EVENT_KEY_PRESS,
            _MASK_KEY_PRESS,
            self._on_key_press,
            None,
        )
        self._mlx.mlx_hook(
            win_ptr,
            _EVENT_WINDOW_CLOSE,
            _MASK_NONE,
            self._on_close,
            None,
        )
        self._mlx.mlx_loop_hook(mlx_ptr, self._on_loop, None)

        self.draw()
        self._mlx.mlx_loop(mlx_ptr)
        self._cleanup()

    def draw(self) -> None:
        """วาดเฟรมปัจจุบัน: พื้นหลัง -> เซลล์ -> กำแพง."""
        pass

    def _write_pixel(self, x: int, y: int, color: int) -> None:
        """เขียนสี 1 พิกเซลลง image buffer (ยังไม่ส่งขึ้นจอ)."""
        pass

    def _write_rect(
        self, x: int, y: int, w: int, h: int, color: int
    ) -> None:
        """เติมสี่เหลี่ยม [x, x+w) x [y, y+h) ด้วยสีเดียวกัน."""
        pass

    def _flush(self) -> None:
        """ส่ง image buffer ขึ้นหน้าต่าง."""
        pass

    def _tile_px(self, col: int) -> int:
        """แปลงคอลัมน์เซลล์เป็นพิกัด x บนหน้าจอ."""
        return col * self.cell_size

    def _tile_py(self, row: int) -> int:
        """แปลงแถวเซลล์เป็นพิกัด y บนหน้าจอ."""
        return row * self.cell_size

    def _on_loop(self, _param: typing.Any) -> int:
        """ถูก MLX เรียกทุก frame: คุมจังหวะ animation ที่นี่ครับ."""
        return 0

    def _on_key_press(self, keycode: int, _param: typing.Any) -> int:
        """กด ESC เพื่อออกสะอาด ๆ ครับ."""
        return 0

    def _on_close(self, _param: typing.Any) -> int:
        """กดปุ่ม X ของหน้าต่างเพื่อออกสะอาด ๆ ครับ."""
        return 0

    def _cleanup(self) -> None:
        """คืนทรัพยากรตามลำดับ: image -> window -> mlx."""
        pass


def mlx_display(
    maze: Maze,
    entry: tuple[int, int],
    exit_pos: tuple[int, int],
    path_str: str,
) -> None:
    """ฟังก์ชันทางลัดสไตล์เดียวกับ ascii_display() ครับ."""
    display = MlxDisplay(maze, entry, exit_pos, path_str)
    display.run()
