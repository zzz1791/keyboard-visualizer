import customtkinter as ctk

BG_COLOR = "black"
BTN_FG_COLOR = "#111111"
BTN_HOVER_COLOR = "#111111"
BTN_BORDER_COLOR = "#444444"
BTN_TEXT_COLOR = "#e084ec"
BTN_PRESSED_FG_COLOR = "white"

UNIT = 22
HEIGHT = 22
KEY_RELEASE_DELAY = 0.075


def get_font():
    return ctk.CTkFont(family="Consolas", size=14, weight="normal")

LAYOUT = [
    [("ESC", 1.25), ("F1", 1), ("F2", 1), ("F3", 1), ("F4", 1), ("F5", 1), ("F6", 1), ("F7", 1), ("DEL", 1)],
    [("`", 1), ("1", 1), ("2", 1), ("3", 1), ("4", 1), ("5", 1), ("6", 1)],
    [("TAB", 1.5), ("Q", 1), ("W", 1), ("E", 1), ("R", 1), ("T", 1), ("Y", 1), ("U", 1), ("I", 1), ("O", 1), ("P", 1)],
    [("CAPS", 1.75), ("A", 1), ("S", 1), ("D", 1), ("F", 1), ("G", 1), ("H", 1), ("J", 1), ("K", 1), ("L", 1)],
    [("SHIFT", 2.25), ("Z", 1), ("X", 1), ("C", 1), ("V", 1), ("B", 1), ("N", 1), ("M", 1)],
    [("CTRL", 1.25), ("WIN", 1.25), ("ALT", 1.25), ("SPACE", 5)]
]

KEY_MAP = {
    "backspace": "BACK",
    "tab": "TAB",
    "caps lock": "CAPS",
    "enter": "ENTER",
    "shift": "SHIFT",
    "left shift": "SHIFT",
    "right shift": "SHIFT",
    "ctrl": "CTRL",
    "left ctrl": "CTRL",
    "right ctrl": "CTRL",
    "alt": "ALT",
    "left alt": "ALT",
    "right alt": "ALT",
    "space": "SPACE",
    "delete": "DEL",
    "up": "↑",
    "down": "↓",
    "left": "←",
    "right": "→",
}
