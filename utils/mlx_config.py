# EVENTS --------------------------------------------------
# EVENT คือ "ประเภทของเหตุการณ์" ที่ X11 แจ้งกลับมาว่าเกิดอะไรขึ้น
# เป็นเลขรหัส event ของ X11: ใช้บอก mlx_hook ว่า "อยากฟังเหตุการณ์ประเภทไหน"
EVENT_KEY_PRESS = 2       # มีการกดแป้นลง
EVENT_KEY_RELEASE = 3     # มีการปล่อยแป้นขึ้น
EVENT_WINDOW_CLOSE = 33   # ปุ่ม X (ClientMessage ไม่ใช่ DestroyNotify)

# EVENT MASKS ---------------------------------------------
# MASK คือตัวกรอง ที่บอก X11 ว่าให้ส่ง event นั้นมาจริง ๆ
# ต้องจับคู่กับ event ให้ถูก ไม่งั้น handler จะไม่ถูกเรียกเลย:
#   EVENT_KEY_PRESS    คู่กับ MASK_KEY_PRESS  (1)
#   EVENT_KEY_RELEASE  คู่กับ MASK_KEY_RELEASE (2)
#   EVENT_WINDOW_CLOSE คู่กับ MASK_NONE        (0)
# กับดักบ่อยสุด (E03): ลงทะเบียน KeyPress แต่ใส่ mask 0 -> กดปุ่มอะไรก็ไม่ทำงาน
MASK_KEY_PRESS = 1
MASK_KEY_RELEASE = 2
MASK_NONE = 0

# CONTROL -------------------------------------------------
KEY_ESC = 65307
KEY_SPACE = 32

# ARROWS --------------------------------------------------
KEY_LEFT = 65361
KEY_RIGHT = 65363
KEY_UP = 65362
KEY_DOWN = 65364

# FUNCTION KEYS -------------------------------------------
KEY_F1 = 65470
KEY_F2 = 65471
KEY_F3 = 65472
KEY_F4 = 65473

# TOP ROW (number keys) -----------------------------------
KEY_0 = 48
KEY_1 = 49
KEY_2 = 50
KEY_3 = 51
KEY_4 = 52
KEY_5 = 53
KEY_6 = 54
KEY_7 = 55
KEY_8 = 56
KEY_9 = 57

# ALPHABET ------------------------------------------------
KEY_A = 97
KEY_B = 98
KEY_C = 99
KEY_D = 100
KEY_E = 101
KEY_F = 102
KEY_G = 103
KEY_H = 104
KEY_I = 105
KEY_J = 106
KEY_K = 107
KEY_L = 108
KEY_M = 109
KEY_N = 110
KEY_O = 111
KEY_P = 112
KEY_Q = 113
KEY_R = 114
KEY_S = 115
KEY_T = 116
KEY_U = 117
KEY_V = 118
KEY_W = 119
KEY_X = 120
KEY_Y = 121
KEY_Z = 122

# NUMPAD (Linux, Num Lock OFF) -----------------------------
KEY_NUMPAD_0 = 65438
KEY_NUMPAD_1 = 65436
KEY_NUMPAD_2 = 65433
KEY_NUMPAD_3 = 65435
KEY_NUMPAD_4 = 65430
KEY_NUMPAD_5 = 65437
KEY_NUMPAD_6 = 65429
KEY_NUMPAD_7 = 65431
KEY_NUMPAD_8 = 65432
KEY_NUMPAD_9 = 65434
KEY_NUMPAD_PLUS = 65451
KEY_NUMPAD_MINUS = 65453
KEY_NUMPAD_STAR = 65450
KEY_NUMPAD_SLASH = 65455
KEY_NUMPAD_DOT = 65439
KEY_NUMPAD_ENTER = 65421

# =============================================================================
# COLORS (0xRRGGBB)
# =============================================================================

C_WHITE = 0xDDDDDD
C_RED = 0xBB3333
C_GREEN = 0x33BB33
C_BLUE = 0x3333BB
C_CYAN = 0x33BBBB
C_MAGENTA = 0xBB33BB
C_YELLOW = 0xBBBB33

# ค่าเหล่านี้คือชื่อเรียกสีของเราเอง (ไม่ใช่ค่าที่ MLX กำหนดให้)
# รูปแบบ 0xRRGGBB: คู่เลขหน้า = แดง, กลาง = เขียว, ท้าย = น้ำเงิน
# write_pixel/write_rect จะแปลงเป็น BGR ให้เองตอนเขียนลง buffer
C_BG = 0x323232         # พื้นหลังทั้งหน้าต่าง (เทาเข้ม)
C_FLOOR = 0x404040      # พื้นช่อง maze ปกติ (เทาเข้มกว่า BG เล็กน้อย)
C_WALL = 0xDDDDDD       # กำแพง (ขาวเงิน สว่างสุดในฉาก จะได้เห็นชัด)
C_ENTRY = 0x2A4C73      # ช่องทางเข้า (น้ำเงินเหล็ก)
C_EXIT = 0x2A4C73       # ช่องทางออก (สีเดียวกับ ENTRY โดยตั้งใจ)
C_PATH = 0x499847       # เส้นเฉลย/passage ที่วาดทับพื้น (เขียวมอส)
C_PATTERN = 0xF9A013    # ช่องพิเศษ/ลวดลาย เช่น เลข 42 (ส้มอำพัน)
C_PLAYER = 0xA54900     # ตัวผู้เล่น/หัวของ path (ส้มไหม้)
C_UI_BG = 0x1D1D1D      # พื้นหลังแผง UI ด้านข้าง (ดำสนิท)
C_UI_ACTIVE = 0xA54900  # ปุ่ม/รายการที่ถูกเลือกอยู่ (สีเดียวกับ PLAYER)
C_UI_INACTIVE = 0x2A4C73  # ปุ่ม/รายการปกติ (สีเดียวกับ ENTRY/EXIT)

# =============================================================================
# TEXT (built-in MLX bitmap font)
# =============================================================================

MLX_CHAR_W = 10
MLX_CHAR_H = 13
