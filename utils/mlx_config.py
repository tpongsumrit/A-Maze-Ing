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

# =============================================================================
# Themes
THEMES = {
    "default": {
        "bg": 0x323232, "floor": 0x404040, "wall": 0xDDDDDD,
        "entry": 0x2A4C73, "exit": 0x2A4C73, "path": 0x499847,
        "pattern": 0xF9A013, "player": 0xA54900,
        "ui_bg": 0x1D1D1D, "ui_active": 0xA54900,
        "ui_inactive": 0x2A4C73, "text": 0xDDDDDD,
    },
    "neon": {
        "bg": 0x0B0B1A, "floor": 0x151528, "wall": 0x00F5FF,
        "entry": 0xFF2E97, "exit": 0xFF2E97, "path": 0x39FF14,
        "pattern": 0xFFD700, "player": 0xFF2E97,
        "ui_bg": 0x050510, "ui_active": 0xFF2E97,
        "ui_inactive": 0x3B3B6B, "text": 0xFFFFFF,
    },
    "light": {
        "bg": 0xF0F0F0, "floor": 0xFFFFFF, "wall": 0x222222,
        "entry": 0x0077CC, "exit": 0x0077CC, "path": 0x2E8B57,
        "pattern": 0xE67E22, "player": 0xCC3333,
        "ui_bg": 0xE0E0E0, "ui_active": 0xCC3333,
        "ui_inactive": 0xAAAAAA, "text": 0x111111,
    },
}
THEME_ORDER = list(THEMES.keys())

# =============================================================================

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
# TEXT (built-in MLX bitmap font)
# =============================================================================

MLX_CHAR_W = 10
MLX_CHAR_H = 15
