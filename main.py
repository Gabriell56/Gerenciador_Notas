import tkinter as tk
from interfaces.interface_menu import Interface_menu

if __name__ == "__main__":
    root = tk.Tk()
    app = Interface_menu(root)
    root.mainloop()