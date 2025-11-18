import tkinter as tk
from ui.ventana import AplicacionCultivos

def main():
    root = tk.Tk()
    app = AplicacionCultivos(root)
    root.mainloop()

if __name__ == "__main__":
    main()