import customtkinter as ctk
from listener import KeyboardListener
from keyboard_app import KeyboardApp

def main():
    ctk.set_appearance_mode("dark")
    listener = KeyboardListener()
    listener.start()
    app = KeyboardApp(listener)
    app.mainloop()

if __name__ == "__main__":
    main()