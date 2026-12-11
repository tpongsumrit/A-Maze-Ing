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
import utils.mlx_config as mc

# CONFIG
# -------------------------------------------------------
# TILE_SIZE: 1 ช่อง (tile) กว้าง-สูงกี่ pixel
#            (รวมพื้นในช่องและขอบกำแพงไว้ในก้อนนี้แล้ว)
TILE_SIZE = 80
# WALL_SIZE: เส้นกำแพงหนากี่ pixel
#            (กินพื้นที่ขอบในช่อง ไม่ได้บวกเพิ่มนอกช่อง)
WALL_SIZE = 4
# BORDER: เว้นขอบว่างรอบกริด ข้างละกี่ช่อง (หน่วยเป็นช่อง ไม่ใช่ pixel)
BORDER = 1
GRID_COLS = 11
GRID_ROWS = 8
# ความกว้างหน้าต่าง = (ช่องแนวนอน + ขอบซ้ายขวา) x ขนาด 1 ช่อง
Width = (GRID_COLS + 2 * BORDER) * TILE_SIZE  # =(11+2)x80 = 1040 pixel
# ความสูงหน้าต่าง = (ช่องแนวตั้ง + ขอบบนล่าง) x ขนาด 1 ช่อง
Height = (GRID_ROWS + 2 * BORDER) * TILE_SIZE  # =(8+2)x80 = 800 pixel
# -------------------------------------------------------


# INIT
# -------------------------------------------------------
# สร้าง wrapper object ของ MiniLibX
# ตอนสร้าง mlx.Mlx() จะโหลด libmlx.so ผ่าน ctypes.CDLL
# แล้วใช้ method ของ object นี้เรียกฟังก์ชัน C ต่อไป
minilibx = mlx.Mlx()

# เปิดการเชื่อมต่อกับ display server
# (X server ผ่าน XCB ใน build Linux นี้)
# คืน mlx_ptr = connection identifier
# (เป็น void* จาก C / int address ใน Python)
# ต้องสร้างก่อนฟังก์ชันที่ใช้ mlx_ptr อื่น ๆ
mlx_ptr = minilibx.mlx_init()

# สร้างหน้าต่างด้วย mlx_new_window(mlx_ptr, width, height, title)
win_ptr = minilibx.mlx_new_window(mlx_ptr, Width, Height, "A_Maze_Ing")

# สร้างภาพในหน่วยความจำ (off-screen image)
# ด้วย mlx_new_image(mlx_ptr, width, height)
# ภาพยังไม่แสดงจนกว่าจะเรียก mlx_put_image_to_window
img_ptr = minilibx.mlx_new_image(mlx_ptr, Width, Height)

# Python wrapper ของ mlx_get_data_addr(img_ptr) คืน tuple:
#   (img_addr, bits_per_pixel, size_line, format)
# - img_addr: writable memoryview ของ buffer ภาพ
# - bits_per_pixel: บิตต่อ pixel ที่ API แจ้ง
# - size_line: bytes ต่อแถว (row stride)
#   offset ของ pixel (x, y) = y*size_line + x*(bpp//8)
# - format: 0 = B8G8R8A8, 1 = A8R8G8B8
#   คือลำดับ byte ของแต่ละ pixel ในหน่วยความจำ
img_addr, _, img_size_line, _ = minilibx.mlx_get_data_addr(img_ptr)
# -------------------------------------------------------

# DRAWING
# -------------------------------------------------------

# render(): คัดลอก buffer ทั้งก้อนลงหน้าต่างที่ (0, 0)
# เรียกหลังจากเขียน img_addr เสร็จเป็นชุด ๆ
# ไม่ใช่การเชื่อมภาพไว้กับหน้าต่างแบบถาวร


def render() -> None:
    minilibx.mlx_put_image_to_window(mlx_ptr, win_ptr, img_ptr, 0, 0)
# -------------------------------------------------------

# HOOKS
# -------------------------------------------------------


# callback ของ KeyPress ได้รับ (keycode, param)
def key_press_handler(keycode: int, param: object) -> int:
    if keycode == mc.KEY_ESC:
        minilibx.mlx_loop_exit(mlx_ptr)
    return 0


# callback ตอนปิดหน้าต่างได้รับ (param,) ตัวเดียว
def close_handler(param: object) -> int:
    minilibx.mlx_loop_exit(mlx_ptr)
    return 0


# mlx_hook(win_ptr, x_event, x_mask, callback, param)
# ลงทะเบียน callback ให้หน้าต่างและเหตุการณ์ที่ระบุ:
# - x_event: รหัสประเภทเหตุการณ์ X11 ที่อยากฟัง
#   เช่น 2 = KeyPress, 33 = ClientMessage ตอนกด X
# - x_mask: bitmask เลือกให้ server ส่ง event นั้นมา
#   ต้องจับคู่ event ให้ถูก เช่น KeyPress ใช้ 1 (1<<0)
#   ถ้า mask ผิด handler อาจไม่ถูกเรียกเลย
#   (กรณี 33 ใช้ 0 ตามตัวอย่างของ MLX)
# - callback: ฟังก์ชันที่จะเรียกเมื่อเกิด event
# - param: ข้อมูลฝากซึ่ง MLX ส่งคืนให้ callback
#   แบบไม่แก้ไข (ส่ง None ได้ถ้าไม่ใช้)
# ที่นี่ใช้ None เพราะ handler ใช้ global อยู่แล้ว
minilibx.mlx_hook(win_ptr, mc.EVENT_KEY_PRESS,
                  mc.MASK_KEY_PRESS, key_press_handler, None)

minilibx.mlx_hook(win_ptr, mc.EVENT_WINDOW_CLOSE,
                  mc.MASK_NONE, close_handler, None)
# -------------------------------------------------------

# mlx_loop(): เข้า event loop และบล็อกตรงนี้
# จนกว่า ESC หรือปุ่ม X จะเรียก mlx_loop_exit()
# cleanup ข้างล่างจึงทำงานหลัง loop จบเท่านั้น
minilibx.mlx_loop(mlx_ptr)

# ความสัมพันธ์ของ resource (ไม่ใช่ parent/child):
#   mlx_ptr : connection ไป display server (สร้างแรก)
#   win_ptr : หน้าต่าง สร้างจาก mlx_ptr
#   img_ptr : ภาพ off-screen resource แยกต่างหาก
#             สร้างจาก mlx_ptr ไม่ขึ้นกับ win_ptr
#             แค่ถูก put_image_to_window วาดลง win_ptr
minilibx.mlx_destroy_image(mlx_ptr, img_ptr)
minilibx.mlx_destroy_window(mlx_ptr, win_ptr)
minilibx.mlx_release(mlx_ptr)
