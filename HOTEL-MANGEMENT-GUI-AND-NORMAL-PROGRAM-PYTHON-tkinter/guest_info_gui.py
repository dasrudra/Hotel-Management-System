import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import hotel_db

class GuestInfoGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Guest Info")
        self.root.state("zoomed")

        self.container = tk.Frame(self.root)
        self.container.pack(fill="both", expand=True)

        self.bg_label = tk.Label(self.container)
        self.bg_label.place(relwidth=1, relheight=1)

        try:
            self.original_image = Image.open("guestinfo_bg.jpg")
        except:
            messagebox.showerror("Error", "guestinfo_bg.jpg not found!")
            self.root.destroy()
            return

        self.bg_photo = None
        self.update_background()

        self.frame = tk.Frame(self.container, bg="white", padx=40, pady=40)
        self.frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            self.frame,
            text="Search Guest Info",
            font=("Segoe UI", 22, "bold"),
            bg="#0f172a",
            fg="white",
            pady=15,
            width=35
        ).pack(pady=(0, 30))

        tk.Label(self.frame, text="Enter Room Number:", bg="white", font=("Segoe UI", 12)).pack(pady=10)
        self.room_entry = tk.Entry(self.frame, font=("Segoe UI", 12), width=20)
        self.room_entry.pack(pady=10)

        tk.Button(
            self.frame,
            text="Search",
            font=("Segoe UI", 13, "bold"),
            bg="#2563eb",
            fg="white",
            width=20,
            height=2,
            command=self.search
        ).pack(pady=20)

        self.result_label = tk.Label(self.frame, bg="white", font=("Segoe UI", 12), justify="left")
        self.result_label.pack(pady=10)

        self.root.bind("<Configure>", self.on_resize)
        self.root.mainloop()

    def search(self):
        room = self.room_entry.get().strip()
        if not room.isdigit():
            messagebox.showerror("Error", "Invalid room number")
            return

        guest = hotel_db.get_guest_by_room(int(room))

        if guest:
            # ✅ Correct order based on your database SELECT
            name = guest[0]
            phone = guest[1]
            address = guest[2]
            category = guest[3]
            room_no = guest[4]
            days = guest[5]

            # Financial fields come AFTER other info
            total = guest[8]
            paid = guest[6]
            pending = guest[9]

            # Status & payment info (middle fields)
            status = guest[6]
            payment_method = guest[-3]
            checkin = guest[-2]
            checkout = guest[-1]

            info = f"""
    Name: {name}
    Phone: {phone}
    Address: {address}
    Category: {category}
    Room No: {room_no}
    Days: {days}
    Total: {total}
    Paid: {paid}
    Pending: {pending}
    Status: {status}
    Payment Method: {payment_method}
    Check-In: {checkin}
    Check-Out: {checkout}
    """
            self.result_label.config(text=info)
        else:
            self.result_label.config(text="Guest not found")

    def update_background(self):
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        if width < 1 or height < 1:
            return
        resized = self.original_image.resize((width, height), Image.Resampling.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(resized)
        self.bg_label.config(image=self.bg_photo)

    def on_resize(self, event):
        self.update_background()

if __name__ == "__main__":
    GuestInfoGUI()