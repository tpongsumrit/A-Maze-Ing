# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  color.py                                          :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: nsomjaip <nsomjaip@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/09 04:08:00 by nsomjaip        #+#    #+#               #
#  Updated: 2026/12/09 04:20:50 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


class Color:

    class Ascii:
        # คือset ANSI Escape Code เป็นตัวจัดการoutput terminal
        # ex Bold , Change color
        RESET = "\033[0m"

        # สีตัวอักษร
        BLACK = "\033[30m"
        RED = "\033[31m"
        GREEN = "\033[32m"
        YELLOW = "\033[33m"
        BLUE = "\033[34m"
        MAGENTA = "\033[35m"
        CYAN = "\033[36m"
        WHITE = "\033[37m"

        # สีพื้นหลังของ char
        BG_BLACK = "\033[40m"
        BG_RED = "\033[41m"
        BG_GREEN = "\033[42m"
        BG_YELLOW = "\033[43m"
        BG_BLUE = "\033[44m"
        BG_MAGENTA = "\033[45m"
        BG_CYAN = "\033[46m"
        BG_WHITE = "\033[47m"

    class Mlx:

        BLACK = 0x000000
        WHITE = 0xFFFFFF
        RED = 0xFF0000
        GREEN = 0x00FF00
        YELLOW = 0xFFFF00
        BLUE = 0x0000FF
        MAGENTA = 0xFF00FF
        CYAN = 0x00FFFF

    @staticmethod
    def wrap(text: str, font_color: str, bg_color: str | None = None,) -> str:
        prefix: str = font_color
        if bg_color is not None:
            prefix += bg_color
        return f"{prefix}{text}{Color.Ascii.RESET}"
