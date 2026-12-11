# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  mlx_display.py                                    :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: nsomjaip <nsomjaip@student.42.fr>         +#+  +:+       +#+         #
#  Created: 2026/12/09 23:14:42 by nsomjaip        #+#    #+#               #
#  Updated: 2026/12/10 21:26:58 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

import mlx
import mlx_config as mc

# CONFIG
# -------------------------------------------------------
TILE_SIZE = 80
WALL_SIZE = 4
BORDER = 1
GRID_COLS = 11
GRID_ROWS = 8
Width = (GRID_COLS + (2 * BORDER)) * TILE_SIZE
Height = (GRID_ROWS + (2 * BORDER)) * TILE_SIZE
# -------------------------------------------------------


# INIT
# -------------------------------------------------------
minilibx = mlx.Mlx()
mlx_ptr = minilibx.mlx_init()
win_ptr = minilibx.mlx_new_window(mlx_ptr, Width, Height, "A_Maze_Ing")
img_ptr = minilibx.mlx_new_image(mlx_ptr, Width, Height)
img_addr, _, img_size_line, _ = minilibx.mlx_get_data_addr(img_ptr)
# -------------------------------------------------------

# DRAWING PRIMITIVES
# -------------------------------------------------------


def write_pixel(x: int, y: int, color: int) -> None:
    if not (0 <= x < Width and 0 <= y < Height):
        return

    byte_index = y * img_size_line + x * 4

    img_addr[byte_index] = color & 0xFF              # น้ำเงิน
    img_addr[byte_index + 1] = (color >> 8) & 0xFF   # เขียว
    img_addr[byte_index + 2] = (color >> 16) & 0xFF  # แดง
    img_addr[byte_index + 3] = 0xFF                  # alpha = ทึบสนิท


def write_rect(x: int, y: int, w: int, h: int, color: int) -> None:
    blue = color & 0xFF
    green = (color >> 8) & 0xFF
    red = (color >> 16) & 0xFF

    row = bytearray([blue, green, red, 0xFF] * w)

    for row_offset in range(h):
        start = ((y + row_offset) * img_size_line) + (x * 4)
        end = start + len(row)
        img_addr[start:end] = row


def render() -> None:
    minilibx.mlx_put_image_to_window(mlx_ptr, win_ptr, img_ptr, 0, 0)
# -------------------------------------------------------

# TILE COORDINATES
# -------------------------------------------------------


def tile_pixel_x(tile_col: int) -> int:
    return (tile_col + BORDER) * TILE_SIZE


def tile_pixel_y(tile_row: int) -> int:
    return (tile_row + BORDER) * TILE_SIZE
# -------------------------------------------------------

# TILE Drawing
# -------------------------------------------------------


def draw_tile(tile_col: int, tile_row: int, color: int) -> None:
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
    pixel_x = tile_pixel_x(tile_col) + WALL_SIZE
    pixel_y = tile_pixel_y(tile_row) + WALL_SIZE
    interior = TILE_SIZE - 2 * WALL_SIZE
    write_rect(pixel_x, pixel_y, interior, interior, color)
# -------------------------------------------------------

# WALL DRAWING
# -------------------------------------------------------


def draw_wall_north(tile_col: int, tile_row: int) -> None:
    """North wall: top edge strip, trimmed at both corners."""
    write_rect(tile_pixel_x(tile_col) + WALL_SIZE, tile_pixel_y(tile_row),
               TILE_SIZE - 2 * WALL_SIZE, WALL_SIZE, mc.C_WALL)


def draw_wall_south(tile_col: int, tile_row: int) -> None:
    """South wall: bottom edge strip, trimmed at both corners."""
    write_rect(tile_pixel_x(tile_col) + WALL_SIZE,
               tile_pixel_y(tile_row) + TILE_SIZE - WALL_SIZE,
               TILE_SIZE - 2 * WALL_SIZE, WALL_SIZE, mc.C_WALL)


def draw_wall_west(tile_col: int, tile_row: int) -> None:
    """West wall: left edge strip, trimmed at both corners."""
    write_rect(tile_pixel_x(tile_col), tile_pixel_y(tile_row) + WALL_SIZE,
               WALL_SIZE, TILE_SIZE - 2 * WALL_SIZE, mc.C_WALL)


def draw_wall_east(tile_col: int, tile_row: int) -> None:
    """East wall: right edge strip, trimmed at both corners."""
    write_rect(tile_pixel_x(tile_col) + TILE_SIZE - WALL_SIZE,
               tile_pixel_y(tile_row) + WALL_SIZE,
               WALL_SIZE, TILE_SIZE - 2 * WALL_SIZE, mc.C_WALL)


def draw_tile_walls(tile_col: int, tile_row: int, bitmask: int) -> None:
    """Draw walls encoded in a 4-bit bitmask.
    Bit layout:
      bit 3 (0b1000) = West
      bit 2 (0b0100) = South
      bit 1 (0b0010) = East
      bit 0 (0b0001) = North

    Extracting each bit: (bitmask >> bit_position) & 1
    If 1, that wall is present and gets drawn.
    """
    if (bitmask >> 3) & 1:
        draw_wall_west(tile_col, tile_row)
    if (bitmask >> 2) & 1:
        draw_wall_south(tile_col, tile_row)
    if (bitmask >> 1) & 1:
        draw_wall_east(tile_col, tile_row)
    if (bitmask >> 0) & 1:
        draw_wall_north(tile_col, tile_row)

# -------------------------------------------------------


DEMO_GRID = [
    [0b0000, 0b0001,  0b0000,  0b1001, 0b0101, 0b0101,
        0b0001, 0b0001, 0b0101, 0b0101, 0b0011],  # row 0
    [0b0010, 0b0100,  0b0000,  0b1010, 0b1001, 0b0011,
        0b1010, 0b1010, 0b1001, 0b0011, 0b1010],  # row 1
    [0b1000, 0b0011,  0b0000,  0b1010, 0b1110, 0b1000,
        0b0110, 0b1100, 0b0010, 0b1110, 0b1010],  # row 2
    [0b0101, 0b1010,  0b0000,  0b1100, 0b0101, 0b0010,
        0b1001, 0b0011, 0b1000, 0b0101, 0b0110],  # row 3
    [0b0110, 0b1001,  0b0000,  0b1001, 0b0011, 0b1010,
        0b1010, 0b1010, 0b1010, 0b1001, 0b0011],  # row 4
    [0b1100, 0b0111,  0b0000,  0b1010, 0b1010, 0b1100,
        0b0010, 0b1000, 0b0110, 0b1010, 0b1010],  # row 5
    [0b1011, 0b1101,  0b0000,  0b1010, 0b1100, 0b0111,
        0b1010, 0b1010, 0b1101, 0b0110, 0b1010],  # row 6
    [0b1110, 0b1111,  0b0000,  0b1100, 0b0101, 0b0101,
        0b0100, 0b0100, 0b0101, 0b0101, 0b0110],  # row 7
]

write_rect(0, 0, Width, Height, mc.C_BG)

for row in range(GRID_ROWS):
    for col in range(GRID_COLS):
        if col == 2:  # gap col - leave as C_FLOOR
            continue
        color = mc.C_FLOOR
        if row == 0 and col == 3:
            color = mc.C_ENTRY
        if row == GRID_ROWS - 1 and col == 10:
            color = mc.C_EXIT
        draw_tile(col, row, color)

for row in range(GRID_ROWS):
    for col in range(GRID_COLS):
        draw_tile_walls(col, row, DEMO_GRID[row][col])

render()


# HOOKS
# -------------------------------------------------------


def key_press_handler(keycode: int, param: object) -> int:
    if keycode == mc.KEY_ESC:
        minilibx.mlx_loop_exit(mlx_ptr)
    return 0


def close_handler(param: object) -> int:
    minilibx.mlx_loop_exit(mlx_ptr)
    return 0


minilibx.mlx_hook(win_ptr, mc.EVENT_KEY_PRESS,
                  mc.MASK_KEY_PRESS, key_press_handler, None)

minilibx.mlx_hook(win_ptr, mc.EVENT_WINDOW_CLOSE,
                  mc.MASK_NONE, close_handler, None)
# -------------------------------------------------------

# Loop
# -------------------------------------------------------
minilibx.mlx_loop(mlx_ptr)
# -------------------------------------------------------

# Clean
# -------------------------------------------------------
minilibx.mlx_destroy_image(mlx_ptr, img_ptr)
minilibx.mlx_destroy_window(mlx_ptr, win_ptr)
minilibx.mlx_release(mlx_ptr)
# -------------------------------------------------------
