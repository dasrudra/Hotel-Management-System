import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import hotel_db


class CheckoutGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Guest Check Out")
        self.root.state("zoomed")

        # ====== CONTAINER ======
        self.container = tk.Frame(self.root)
        self.container.pack(fill="both", expand=True)

        # ====== BACKGROUND ======
        self.bg_label = tk.Label(self.container)
        self.bg_label.place(relwidth=1, relheight=1)

        try:
            self.original_image = Image.open("checkout_bg.jpg")
        except:
            messagebox.showerror("Error", "checkout_bg.jpg not found!")
            self.root.destroy()
            return

        self.bg_photo = None
        self.update_background()

        # ====== MAIN FRAME ======
        frame = tk.Frame(self.container, bg="white", padx=40, pady=40)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="Guest Check Out",
                 font=("Segoe UI", 22, "bold"),
                 bg="#0f172a",
                 fg="white",
                 pady=15,
                 width=25).pack(pady=20)

        tk.Label(frame, text="Enter Room Number:",
                 font=("Segoe UI", 12),
                 bg="white").pack(pady=10)

        self.room_entry = tk.Entry(frame, font=("Segoe UI", 12))
        self.room_entry.pack(pady=10)

        tk.Button(frame,
                  text="Check Pending",
                  font=("Segoe UI", 12),
                  command=self.check_pending).pack(pady=10)

        tk.Button(frame,
                  text="Check Out",
                  font=("Segoe UI", 12),
                  bg="#dc2626",
                  fg="white",
                  command=self.checkout).pack(pady=10)

        self.root.bind("<Configure>", self.on_resize)
        self.root.mainloop()

    # =========================
    # BACKGROUND RESIZE
    # =========================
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

    # =========================
    # CHECK PENDING
    # =========================
    def check_pending(self):
        room = self.room_entry.get()

        if not room.isdigit():
            messagebox.showerror("Error", "Enter valid room number")
            return

        pending = hotel_db.get_pending_amount(int(room))

        if pending is None:
            messagebox.showerror("Error", "Room not found")
            return

        if pending == 0:
            messagebox.showinfo("Info", "No pending payment. You can check out.")
        else:
            answer = messagebox.askyesno(
                "Pending Payment",
                f"Pending amount: {pending}\n\nDo you want to clear it now?"
            )

            if answer:
                hotel_db.clear_pending_payment(int(room))
                messagebox.showinfo("Success", "Pending cleared successfully!")

    # =========================
    # CHECKOUT
    # =========================
    def checkout(self):
        room = self.room_entry.get()

        if not room.isdigit():
            messagebox.showerror("Error", "Enter valid room number")
            return

        pending = hotel_db.get_pending_amount(int(room))

        if pending is None:
            messagebox.showerror("Error", "Room not found")
            return

        if pending > 0:
            messagebox.showerror(
                "Error",
                f"Pending payment {pending} must be cleared before checkout."
            )
            return

        success = hotel_db.checkout_guest(int(room))

        if success:
            messagebox.showinfo("Success", "Guest checked out successfully!")
        else:
            messagebox.showerror("Error", "Checkout failed")


if __name__ == "__main__":
    CheckoutGUI()