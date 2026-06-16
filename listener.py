import keyboard
import threading

class KeyboardListener:
    def __init__(self):
        self.pressed_keys = set()
        self._thread = None

    def _callback(self, event):
        key = event.name.lower()
        if event.event_type == keyboard.KEY_DOWN:
            self.pressed_keys.add(key)
        elif event.event_type == keyboard.KEY_UP:
            self.pressed_keys.discard(key)

    def start(self):
        def run_listener():
            keyboard.hook(self._callback)
            keyboard.wait()
            
        self._thread = threading.Thread(target=run_listener, daemon=True)
        self._thread.start()

    def get_pressed_keys(self):
        return self.pressed_keys.copy()
