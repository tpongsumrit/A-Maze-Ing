# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  mlx_display.py                                    :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: nsomjaip <nsomjaip@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/09 23:14:42 by nsomjaip        #+#    #+#               #
#  Updated: 2026/12/10 05:12:58 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

import mlx  # type: ignore
import utils.mlx_config as mc

minilibx = mlx.Mlx()
# สร้างตัว obj ที่เก็บ MLX ที่จะแปลงจาก .so(Shared Object) ใน c

mlx_ptr = minilibx.mlx_init()
# เป็นการคุยกับ Linux ให้ส่งptr กลับมาโดยเอามาใช้คล้ายcontroler

win_ptr = minilibx.mlx_new_window(mlx_ptr, 800, 600, "A_Maze_Ing")
# เป็นการสร้าง window มา โดยส่ง ptrของmlx, Width, Height and Title Name

# param ถ้าเป็น c จะส่งเป็น struct
# แต่ใน python เราส่งเป็นก้อนได้
# เอาไว้ใช้ใน specific event ใน specific window
# แต่ทั่วไปที่ไม่ใช้ให้ส่ง None ไป


def key_press_handler(keycode: int, param: object) -> int:
    if keycode == mc.KEY_ESC:
        minilibx.mlx_loop_exit(mlx_ptr)
    return 0


def close_handler(param: object) -> int:
    minilibx.mlx_loop_exit(mlx_ptr)
    return 0


# เป็นการบอกว่าถ้าเกิด event แบบไหนให้ทำยังไง
# event คือบอกว่าอยากได้อะไร
# event_mask คือสิ่งที่เรารับมา
# callback function ที่เราจะให้ใช้เมื่อเกิด event
# เป็น None เพราะไม่ได้อยากฝากข้อมูลอะไรไป
minilibx.mlx_hook(win_ptr, mc.EVENT_KEY_PRESS,
                  mc.MASK_KEY_PRESS, key_press_handler, None)

minilibx.mlx_hook(win_ptr, mc.EVENT_WINDOW_CLOSE,
                  mc.MASK_NONE, close_handler, None)

minilibx.mlx_loop(mlx_ptr)

# ┌─────────────────────────────────────────┐
# │ mlx_ptr(การเชื่อมต่อจอ)                     │
# │   └─ win_ptr(หน้าต่าง)                     │
# │        └─ img_ptr(ภาพ)  ← สร้างทีหลังสุด     │
# └─────────────────────────────────────────┘

# parameter ของทางc รับ2 parameter
# และwin_ptr บอกหน้าต่างไหนจะทำลาย
# mlx_ptr เชื่อมกับ X11 ให้ไปบอกserverว่าลบ
minilibx.mlx_destroy_window(mlx_ptr, win_ptr)
minilibx.mlx_release(mlx_ptr)
