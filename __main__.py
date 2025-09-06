import tkinter as tk
from core import start_question

window = tk.Tk()
window.title("Quiz")

def set_window_to_center(override_width=None, override_height=None):
    # Get window width and height
    win_width = override_width or window.winfo_width()
    win_height = override_height or window.winfo_height()

    # Get screen width and height
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    # Calculate x and y coordinates to center the window
    x = (screen_width // 2) - (win_width // 2)
    y = (screen_height // 2) - (win_height // 2)

    # Set window position
    window.geometry(f"{win_width}x{win_height}+{x}+{y}")


# size
window.minsize(600, 400)
window.maxsize(1200, 800)

# center window
set_window_to_center(override_width=800, override_height=600)

# functions
def clicked():
    print("clicked")

start_question(window)

# main loop
def render():
    # print("rendering")
    window.update_idletasks()
    window.update()

while True:
    render()