import time

import mlx
import utils.mlx_config as mc
from mazegen.maze import Maze

# -------------------------------------------------------
TILE_SIZE = 50
WALL_SIZE = 1
BORDER = 1
UI_W = 300
UI_BTN_H = 30
UI_BTN_W = UI_W - 120
ANIM_STEP_DELAY = 0.2
# -------------------------------------------------------


class MlxDisplay():
    def __init__(self, maze: Maze):
        self.maze = maze
        self.grid_cols = maze.width
        self.grid_rows = maze.height
        self.maze_w = (self.grid_cols + (2 * BORDER)) * TILE_SIZE
        self.win_w = self.maze_w + UI_W
        self.win_h = (self.grid_rows + (2 * BORDER)) * TILE_SIZE

        self.theme_index = 0
        self.theme = mc.THEMES[mc.THEME_ORDER[self.theme_index]]

        self.minilibx = mlx.Mlx()

        self.mlx_ptr = self.minilibx.mlx_init()

        self.win_ptr = self.minilibx.mlx_new_window(
            self.mlx_ptr, self.win_w, self.win_h, "A_Maze_Ing")

        self.img_ptr = self.minilibx.mlx_new_image(self.mlx_ptr,
                                                   self.win_w, self.win_h)
        tuple_data_addr = self.minilibx.mlx_get_data_addr(self.img_ptr)
        self.img_addr, _, self.img_size_line, _ = tuple_data_addr
        self._ui_texts: list[tuple[str, int, int]] = []

    def run(self, entry: tuple[int, int], exit_pos: tuple[int, int],
            path_cells: list[tuple[int, int]]) -> None:

        self.entry = entry
        self.exit = exit_pos
        self.animation_path = path_cells
        self.animation_active = False

        self.render_scene(self.entry, self.exit, self.animation_path)

        self.minilibx.mlx_loop_hook(self.mlx_ptr, self.animation_handler, None)

        self.minilibx.mlx_hook(self.win_ptr, mc.EVENT_KEY_PRESS,
                               mc.MASK_KEY_PRESS, self.key_press_handler, None)
        self.minilibx.mlx_hook(self.win_ptr, mc.EVENT_WINDOW_CLOSE,
                               mc.MASK_NONE, self.close_handler, None)

        try:
            self.minilibx.mlx_loop(self.mlx_ptr)
        finally:
            self.minilibx.mlx_destroy_image(self.mlx_ptr, self.img_ptr)
            self.minilibx.mlx_destroy_window(self.mlx_ptr, self.win_ptr)
            self.minilibx.mlx_release(self.mlx_ptr)

    # Image Drawing
    # -------------------------------------------------------

    def write_pixel(self, x: int, y: int, color: int) -> None:
        if not (0 <= x < self.win_w and 0 <= y < self.win_h):
            return

        byte_index = y * self.img_size_line + x * 4
        self.img_addr[byte_index] = color & 0xFF              # น้ำเงิน
        self.img_addr[byte_index + 1] = (color >> 8) & 0xFF   # เขียว
        self.img_addr[byte_index + 2] = (color >> 16) & 0xFF  # แดง
        self.img_addr[byte_index + 3] = 0xFF

    def write_rect(self, x: int, y: int, w: int, h: int, color: int) -> None:
        blue = color & 0xFF
        green = (color >> 8) & 0xFF
        red = (color >> 16) & 0xFF

        # แปลงlist เป็นก้อนbyte 4 bytes แล้ว * ด้วยจำนวนความกว้างของ pixel(w)
        row = bytearray([blue, green, red, 0xFF] * w)

        # วนทีละแถว: แถวจริงคือ y + row_offset, จุดเริ่มแถวข้ามตามimg_size_line
        # แล้วเลื่อนขวา x*4 bytes วางแถวสี row ลง buffer ตั้งแต่ start ถึง end
        for row_offset in range(h):
            start = ((y + row_offset) * self.img_size_line) + (x * 4)
            end = start + len(row)
            self.img_addr[start:end] = row

    def render(self) -> None:
        self.minilibx.mlx_put_image_to_window(self.mlx_ptr,
                                              self.win_ptr,
                                              self.img_ptr,
                                              0, 0)

    # TILE COORDINATES
    # -------------------------------------------------------
    @staticmethod
    def tile_pixel_x(tile_col: int) -> int:
        return (tile_col + BORDER) * TILE_SIZE

    @staticmethod
    def tile_pixel_y(tile_row: int) -> int:
        return (tile_row + BORDER) * TILE_SIZE

    # Image Drawing
    # -------------------------------------------------------
    def draw_tile(self, tile_col: int, tile_row: int, color: int) -> None:
        """
         Visual layout (TILE_SIZE=8, WALL_SIZE=1):
             W W W W W W W W   <- north wall row
             W . . . . . . W   <- east/west wall columns
             W . . . . . . W
             W . . . . . . W   <- interior (. = filled here by draw_tile)
             W . . . . . . W
             W . . . . . . W
             W . . . . . . W
             W W W W W W W W   <- south wall row
         """
        pixel_x = self.tile_pixel_x(tile_col) + WALL_SIZE
        pixel_y = self.tile_pixel_y(tile_row) + WALL_SIZE
        interior = TILE_SIZE - 2 * WALL_SIZE
        self.write_rect(pixel_x, pixel_y, interior, interior, color)

    def draw_wall_north(self, tile_col: int, tile_row: int) -> None:
        """North wall: top edge strip, trimmed at both corners."""
        self.write_rect(self.tile_pixel_x(tile_col) + WALL_SIZE,
                        self.tile_pixel_y(tile_row),
                        TILE_SIZE - 2 * WALL_SIZE, WALL_SIZE,
                        self.theme["wall"])

    def draw_wall_south(self, tile_col: int, tile_row: int) -> None:
        """South wall: bottom edge strip, trimmed at both corners."""
        self.write_rect(self.tile_pixel_x(tile_col) + WALL_SIZE,
                        self.tile_pixel_y(tile_row) + TILE_SIZE - WALL_SIZE,
                        TILE_SIZE - 2 * WALL_SIZE, WALL_SIZE,
                        self.theme["wall"])

    def draw_wall_west(self, tile_col: int, tile_row: int) -> None:
        """West wall: left edge strip, trimmed at both corners."""
        self.write_rect(self.tile_pixel_x(tile_col),
                        self.tile_pixel_y(tile_row) + WALL_SIZE,
                        WALL_SIZE, TILE_SIZE - 2 * WALL_SIZE,
                        self.theme["wall"])

    def draw_wall_east(self, tile_col: int, tile_row: int) -> None:
        """East wall: right edge strip, trimmed at both corners."""
        self.write_rect(self.tile_pixel_x(tile_col) + TILE_SIZE - WALL_SIZE,
                        self.tile_pixel_y(tile_row) + WALL_SIZE,
                        WALL_SIZE, TILE_SIZE - 2 * WALL_SIZE,
                        self.theme["wall"])

    def draw_tile_walls(self, tile_col: int,
                        tile_row: int, cell: Maze.Cell) -> None:
        if cell.walls["left"]:
            self.draw_wall_west(tile_col, tile_row)
        if cell.walls["bottom"]:
            self.draw_wall_south(tile_col, tile_row)
        if cell.walls["right"]:
            self.draw_wall_east(tile_col, tile_row)
        if cell.walls["top"]:
            self.draw_wall_north(tile_col, tile_row)

    # Color Conversion
    # -------------------------------------------------------
    @staticmethod
    def change_color_format(color: int) -> int:
        # color ปกติเราใช้เป็น 0xRRGGBB -> 0xBBGGRR
        # cuz mlx_string_put want this format
        r = (color >> 16) & 0xFF
        g = (color >> 8) & 0xFF
        b = color & 0xFF
        return (b << 16) | (g << 8) | r

    # HOOKS
    # -------------------------------------------------------

    def key_press_handler(self, keycode: int, param: object) -> int:
        if keycode == mc.KEY_ESC:
            self.minilibx.mlx_loop_exit(self.mlx_ptr)
            return 0

        if keycode == mc.KEY_A:
            self.animation_active = True
            self.animation_show = 0
            self.animation_last = 0.0
            self.render_scene(self.entry, self.exit, [])
            return 0

        if keycode == mc.KEY_T:
            self.theme_index = (self.theme_index + 1) % len(mc.THEME_ORDER)
            self.theme = mc.THEMES[mc.THEME_ORDER[self.theme_index]]
            path = (self.animation_path[:self.animation_show]
                    if self.animation_active else [])
            self.render_scene(self.entry, self.exit, path)
            return 0

        return 0

    def close_handler(self, param: object) -> int:
        self.minilibx.mlx_loop_exit(self.mlx_ptr)
        return 0

    def animation_handler(self, param: object) -> None:
        if not self.animation_active:
            return
        if self.animation_show >= len(self.animation_path):
            self.animation_active = False
            return

        now = time.monotonic()
        if now - self.animation_last < ANIM_STEP_DELAY:
            return

        self.animation_last = now
        self.animation_show += 1
        self.render_scene(self.entry,
                          self.exit,
                          self.animation_path[:self.animation_show])

    # SCENE RENDER
    # -------------------------------------------------------

    def render_scene(self, entry: tuple[int, int],
                     exit_pos: tuple[int, int],
                     path_cells: list[tuple[int, int]]) -> None:
        """Draw entire scene in correct layer order, then push.
        Each line is one conceptual layer. Order is everything:
        a later call draws over an earlier one wherever they overlap.
        """
        self.draw_floor()
        self.draw_pattern()
        self.draw_path(path_cells)
        self.draw_overlay(entry, exit_pos)
        self.draw_ui()
        self.render()
        self.draw_ui_text()

    def draw_floor(self) -> None:
        """Layer 1: Fill window background, then all maze tile interiors.
        Background covers the full window including the border margin.
        Everything else draws on top of this.
        """
        self.write_rect(0, 0, self.win_w, self.win_h, self.theme["bg"])
        for row in range(self.grid_rows):
            for col in range(self.grid_cols):
                self.draw_tile(col, row, self.theme["floor"])

    def draw_pattern(self) -> None:
        """Layer 2: Pattern tiles - decorative cells, drawn over floor."""
        for row_cells in self.maze.grid:
            for cell in row_cells:
                if cell.is_it42:
                    self.draw_tile(cell.col, cell.row, self.theme["pattern"])

    def draw_path(self, path_cells: list[tuple[int, int]]) -> None:
        """Layer 3: Solution path, drawn after pattern tiles."""
        for tile_col, tile_row in path_cells:
            self.draw_tile(tile_col, tile_row, self.theme["path"])

    def draw_overlay(self, entry: tuple[int, int],
                     exit_pos: tuple[int, int]) -> None:
        """Layer 4 + 5: Entry, exit, and all walls.
        Entry and exit are drawn AFTER path so they are always visible
        even if the path passes through them.
        Walls are drawn after tile fills - with inset tiles this is
        conventional, not required: wall strips and tile interiors occupy
        different pixels and never overlap.
        """
        self.draw_tile(*entry, self.theme["entry"])
        self.draw_tile(*exit_pos, self.theme["exit"])
        for row in range(self.grid_rows):
            for col in range(self.grid_cols):
                cell = self.maze.grid[row][col]
                self.draw_tile_walls(col, row, cell)

    def draw_ui(self) -> None:
        """Layer 6 + 7: UI panel - a completely separate x-region.
        UI panel lives to the right of the maze (x >= MAZE_W).
        Never overlaps maze area - drawn independently.
        """
        ui_center_x = self.maze_w + UI_W // 2
        self.write_rect(self.maze_w, 0, UI_W, self.win_h, self.theme["ui_bg"])
        labels = [
            (f"Gen:{self.maze.config['algorithm']}",
             self.theme["ui_inactive"]),
            ("Solve:BFS", self.theme["ui_inactive"]),
            ("T:Change Theme", self.theme["ui_active"]),
            ("A:Animation", self.theme["ui_active"]),
        ]
        self._ui_texts.clear()
        for i, (text, label_color) in enumerate(labels):
            label_x = ui_center_x - UI_BTN_W // 2
            label_y = TILE_SIZE + i * (UI_BTN_H * 2)
            self.write_rect(label_x, label_y, UI_BTN_W, UI_BTN_H, label_color)
            text_x = ui_center_x - (len(text) * mc.MLX_CHAR_W) // 2
            text_y = label_y + (UI_BTN_H - mc.MLX_CHAR_H) // 2
            self._ui_texts.append((text, text_x, text_y))

    def draw_ui_text(self) -> None:
        for text, text_x, text_y in self._ui_texts:
            self.minilibx.mlx_string_put(
                self.mlx_ptr, self.win_ptr, text_x, text_y,
                self.change_color_format(self.theme["text"]), text)
