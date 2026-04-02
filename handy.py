import tkinter as tk
import keyboard

root = tk.Tk()
root.title("Handy")
root.geometry("300x220+200+150")
root.attributes("-topmost", True)
root.overrideredirect(True)
root.attributes("-alpha", 0.95)
root.config(cursor="cross")

text = tk.Text(
    root,
    bg="#2f302f",
    fg="white",
    relief="flat",
    insertbackground="white"   # typing cursor color
)
text.pack(fill="both", expand=True, padx=10, pady=10)


def start_move(event):
    root.x = event.x
    root.y = event.y

def do_move(event):
    x = event.x_root - root.x
    y = event.y_root - root.y
    root.geometry(f"+{x}+{y}")

text.bind("<Button-2>", start_move)
text.bind("<B2-Motion>", do_move)

# -----------------------------
# Hide / show / quit
# -----------------------------
def hide_note(event=None):
    root.withdraw()

def show_note():
    root.deiconify()
    root.lift()
    root.attributes("-topmost", True)
    text.focus_set()

def quit_app():
    keyboard.unhook_all_hotkeys()
    root.destroy()

# right click = hide instead of destroy
root.bind("<Button-3>", hide_note)

# if Windows tries to close it, hide instead
root.protocol("WM_DELETE_WINDOW", hide_note)


show_requested = False
quit_requested = False

def request_show():
    global show_requested
    show_requested = True

def request_quit():
    global quit_requested
    quit_requested = True

keyboard.add_hotkey("shift+ctrl", request_show)
keyboard.add_hotkey("shift+del", request_quit)

def check_requests():
    global show_requested, quit_requested

    if show_requested:
        show_requested = False
        show_note()

    if quit_requested:
        quit_requested = False
        quit_app()
        return

    root.after(100, check_requests)

check_requests()
root.mainloop()