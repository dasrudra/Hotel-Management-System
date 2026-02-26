import hotel_db
#hotel_db.init_db()

from tkinter import *
from subprocess import call
from PIL import Image, ImageTk
import sys

# ---------------- MAIN WINDOW ----------------
root = Tk()
root.title("Hotel Management System")
root.geometry("1200x750")
root.state("zoomed")

# ---------------- LOAD BACKGROUND IMAGE ----------------
try:
    bg_image = Image.open("bg.jpg")
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    bg_image = bg_image.resize((screen_width, screen_height))
    bg_photo = ImageTk.PhotoImage(bg_image)
    bg_label = Label(root, image=bg_photo)
    bg_label.image = bg_photo
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
except:
    print("ERROR: bg.jpg not found!")

# ---------------- BUTTON ACTION ----------------
def open_window(file):
    call([sys.executable, file])

# ---------------- HEADER ----------------
header = Frame(root, bg="#111827")
header.place(relwidth=1, height=100)

Label(
    header,
    text="HOTEL MANAGEMENT SYSTEM",
    font=("Segoe UI", 32, "bold"),
    bg="#111827",
    fg="white"
).pack(pady=25)

# ---------------- BUTTON FRAME ----------------
container = Frame(root, bg="#000000")
container.place(relx=0.5, rely=0.55, anchor="center")
container.grid_columnconfigure(0, weight=1)

def create_button(row, text, color, file):
    btn = Button(
        container,
        text=text,
        font=("Segoe UI", 18, "bold"),
        width=30,
        height=2,
        bg=color,
        fg="white",
        bd=0,
        cursor="hand2",
        activebackground=color,
        activeforeground="white",
        command=lambda: open_window(file)
    )
    btn.grid(row=row, column=0, pady=12)

# ---------------- BUTTONS ----------------
create_button(0, "🧑‍💼➡️  Guest Check In", "#2563eb", "checkin_gui.py")
create_button(1, "📋  View Guest List", "#16a34a", "list_gui.py")
create_button(2, "🚶⬅️  Guest Check Out", "#f59e0b", "checkout_gui.py")
create_button(3, "🏨✨  Guest Information", "#7c3aed", "guest_info_gui.py")

# ---------------- EXIT BUTTON ----------------
Button(
    root,
    text="❌ Exit",
    font=("Segoe UI", 14, "bold"),
    bg="#dc2626",
    fg="white",
    bd=0,
    cursor="hand2",
    command=root.destroy
).place(relx=0.97, rely=0.02, anchor="ne")

root.mainloop()