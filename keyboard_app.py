import customtkinter as ctk
import config
import time

class KeyboardApp(ctk.CTk):
    def __init__(self, listener):
        super().__init__()
        self.listener = listener
        self.buttons = {}
        
        self.overrideredirect(True)
        self.attributes("-topmost", True)
        self.resizable(False, False)
        
        self.normal_font = config.get_font()
        
        self._x = 0
        self._y = 0
        self.last_active = {}
        self.button_states = {}
        
        self._setup_ui()
        self.update_keyboard()

    def start_move(self, event):
        self._x = event.x_root
        self._y = event.y_root

    def move(self, event):
        dx = event.x_root - self._x
        dy = event.y_root - self._y
        self.geometry(f"+{self.winfo_x() + dx}+{self.winfo_y() + dy}")
        self._x = event.x_root
        self._y = event.y_root

    def _setup_ui(self):
        self.frame = ctk.CTkFrame(
            self,
            fg_color=config.BG_COLOR,
            corner_radius=0
        )
        self.frame.pack()

        row_widths = [
            sum(units for _, units in row)
            for row in config.LAYOUT
        ]
        max_units = max(row_widths)

        y = 0
        for row in config.LAYOUT:
            row_units = sum(units for _, units in row)
            scale = max_units / row_units
            x = 0

            for key, units in row:
                width = round(config.UNIT * units * scale)
                btn = ctk.CTkButton(
                    self.frame,
                    text=key,
                    width=width,
                    height=config.HEIGHT,
                    corner_radius=0,
                    fg_color=config.BTN_FG_COLOR,
                    hover_color=config.BTN_HOVER_COLOR,
                    border_width=0,
                    border_color=config.BTN_BORDER_COLOR,
                    text_color=config.BTN_TEXT_COLOR,
                    font=self.normal_font
                )
                btn.place(x=x, y=y)
                
                btn.bind("<Button-1>", self.start_move)
                btn.bind("<B1-Motion>", self.move)

                self.buttons.setdefault(key, []).append(btn)
                x += width

            y += config.HEIGHT

        keyboard_width = max(
            sum(int(config.UNIT * units) for _, units in row)
            for row in config.LAYOUT
        )
        keyboard_height = len(config.LAYOUT) * config.HEIGHT

        self.frame.configure(
            width=keyboard_width,
            height=keyboard_height
        )
        self.geometry(f"{keyboard_width}x{keyboard_height}")

    def update_keyboard(self):
        now = time.time()
        pressed_keys = self.listener.get_pressed_keys()
        active = {config.KEY_MAP.get(key, key.upper()) for key in pressed_keys}

        for key in active:
            self.last_active[key] = now

        for key_name, btn_list in self.buttons.items():
            pressed = key_name in active or (now - self.last_active.get(key_name, 0)) < config.KEY_RELEASE_DELAY
            if self.button_states.get(key_name) != pressed:
                self.button_states[key_name] = pressed
                for btn in btn_list:
                    if pressed:
                        btn.configure(
                            fg_color=config.BTN_PRESSED_FG_COLOR,
                            font=self.normal_font
                        )
                    else:
                        btn.configure(
                            fg_color=config.BTN_FG_COLOR,
                            text_color=config.BTN_TEXT_COLOR,
                            font=self.normal_font
                        )

        self.after(16, self.update_keyboard)
