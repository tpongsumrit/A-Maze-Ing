import mlx
import mlx_config as mc


# CONCEPTS:
#   - There are NO real layers in MLX - just one flat pixel buffer
#   - "Layering" = draw order: last draw wins
#   - The compositor pattern: one named function per conceptual layer
#   - Separating maze area from UI panel (two x-regions)
#   Draw stack (bottom to top):
#     Maze area -------------------------------------------
#     1. floor fill          - background + all tile interiors
#     2. pattern tiles       - special cells drawn over floor
#     3. path                - solution path drawn over pattern
#     4. entry / exit tiles  - drawn AFTER path, always visible
#     5. walls               - drawn after tiles (conventional)
#     UI panel --------------------------------------------
#     6. UI background       - fills the right panel
#     7. UI content          - drawn over panel background

# CONFIG
# -------------------------------------------------------
TILE_SIZE = 50
WALL_SIZE = 1
BORDER = 1
GRID_COLS = 8
GRID_ROWS = 8
UI_W = 400
UI_BTN_H = 30
UI_BTN_W = UI_W - 120
MAZE_W = (GRID_COLS + 2 * BORDER) * TILE_SIZE
WIN_W = MAZE_W + UI_W
WIN_H = (GRID_ROWS + (2 * BORDER)) * TILE_SIZE
# -------------------------------------------------------


# INIT
# -------------------------------------------------------
minilibx = mlx.Mlx()
mlx_ptr = minilibx.mlx_init()
win_ptr = minilibx.mlx_new_window(mlx_ptr, WIN_W, WIN_H, "A_Maze_Ing")
img_ptr = minilibx.mlx_new_image(mlx_ptr, WIN_W, WIN_H)
img_addr, _, img_size_line, _ = minilibx.mlx_get_data_addr(img_ptr)
# -------------------------------------------------------

# DRAWING PRIMITIVES
# -------------------------------------------------------


def write_pixel(x: int, y: int, color: int) -> None:
    if not (0 <= x < WIN_W and 0 <= y < WIN_H):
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

    # แปลงlist เป็นก้อนbyte 4 bytes แล้ว * ด้วยจำนวนความกว้างของ pixel(w)
    row = bytearray([blue, green, red, 0xFF] * w)

    # วนทีละแถว: แถวจริงคือ y + row_offset, จุดเริ่มแถวข้ามตาม img_size_line
    # แล้วเลื่อนขวา x*4 bytes วางแถวสี row ลง buffer ตั้งแต่ start ถึง end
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

# TEST_DATA
# -------------------------------------------------------


MAZE_GRID = [
    #  col0    col1    col2    col3    col4    col5    col6    col7
    [0b1001, 0b0101, 0b0101, 0b0001, 0b0001, 0b0101, 0b0101, 0b0011],  # row 0
    [0b1010, 0b1001, 0b0011, 0b1010, 0b1010, 0b1001, 0b0011, 0b1010],  # row 1
    [0b1010, 0b1110, 0b1000, 0b0110, 0b1100, 0b0010, 0b1110, 0b1010],  # row 2
    [0b1100, 0b0101, 0b0010, 0b1111, 0b1111, 0b1000, 0b0101, 0b0110],  # row 3
    [0b1001, 0b0011, 0b1010, 0b1111, 0b1111, 0b1010, 0b1001, 0b0011],  # row 4
    [0b1010, 0b1010, 0b1100, 0b0011, 0b1001, 0b0110, 0b1010, 0b1010],  # row 5
    [0b1010, 0b1100, 0b0111, 0b1010, 0b1010, 0b1101, 0b0110, 0b1010],  # row 6
    [0b1100, 0b0101, 0b0101, 0b0100, 0b0100, 0b0101, 0b0101, 0b0110],  # row 7
]

ENTRY = (0, 0)
EXIT = (7, 7)

PATH = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 3), (2, 3), (2, 4), (2, 5),
        (3, 5), (3, 6), (3, 7), (4, 7), (5, 7), (6, 7), (7, 7)]

PATTERN = [(3, 3), (4, 3), (3, 4), (4, 4)]
# -------------------------------------------------------

# COMPOSITOR LAYERS
# -------------------------------------------------------


def draw_floor() -> None:
    """Layer 1: Fill window background, then all maze tile interiors.
    Background covers the full window including the border margin.
    Everything else draws on top of this.
    """
    write_rect(0, 0, WIN_W, WIN_H, mc.C_BG)
    for row in range(GRID_ROWS):
        for col in range(GRID_COLS):
            draw_tile(col, row, mc.C_FLOOR)


def draw_pattern() -> None:
    """Layer 2: Pattern tiles - decorative cells, drawn over floor."""
    for tile_col, tile_row in PATTERN:
        draw_tile(tile_col, tile_row, mc.C_PATTERN)


def draw_path() -> None:
    """Layer 3: Solution path, drawn after pattern tiles."""
    for tile_col, tile_row in PATH:
        draw_tile(tile_col, tile_row, mc.C_PATH)


def draw_overlay() -> None:
    """Layer 4 + 5: Entry, exit, and all walls.
    Entry and exit are drawn AFTER path so they are always visible
    even if the path passes through them.
    Walls are drawn after tile fills - with inset tiles this is
    conventional, not required: wall strips and tile interiors occupy
    different pixels and never overlap.
    """
    draw_tile(*ENTRY, mc.C_ENTRY)
    draw_tile(*EXIT,  mc.C_EXIT)
    for row in range(GRID_ROWS):
        for col in range(GRID_COLS):
            draw_tile_walls(col, row, MAZE_GRID[row][col])


def draw_ui() -> None:
    """Layer 6 + 7: UI panel - a completely separate x-region.
    UI panel lives to the right of the maze (x >= MAZE_W).
    Never overlaps maze area - drawn independently.
    """
    ui_center_x = MAZE_W + UI_W // 2
    write_rect(MAZE_W, 0, UI_W, WIN_H, mc.C_UI_BG)
    labels = [
        (UI_BTN_W, UI_BTN_H, mc.C_UI_ACTIVE),
        (UI_BTN_W, UI_BTN_H, mc.C_UI_INACTIVE),
        (UI_BTN_W, UI_BTN_H, mc.C_UI_INACTIVE),
        (UI_BTN_W, UI_BTN_H, mc.C_UI_INACTIVE),
    ]
    for i, (label_w, label_h, label_color) in enumerate(labels):
        label_x = ui_center_x - label_w // 2
        label_y = TILE_SIZE + i * (UI_BTN_H * 2)
        write_rect(label_x, label_y, label_w, label_h, label_color)
# -------------------------------------------------------

# SCENE RENDER
# -------------------------------------------------------


def render_scene() -> None:
    """Draw entire scene in correct layer order, then push.
    Each line is one conceptual layer. Order is everything:
    a later call draws over an earlier one wherever they overlap.
    """
    draw_floor()
    draw_pattern()
    draw_path()
    draw_overlay()
    draw_ui()
    render()


render_scene()
# -------------------------------------------------------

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
