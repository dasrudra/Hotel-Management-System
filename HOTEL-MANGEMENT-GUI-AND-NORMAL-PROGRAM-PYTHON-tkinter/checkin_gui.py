import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from PIL import Image, ImageTk
import hotel_db
import hotel_utils


class CheckInGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Guest Check In")
        self.root.state("zoomed")

        # ====== MAIN CONTAINER ======
        self.container = tk.Frame(self.root)
        self.container.pack(fill="both", expand=True)

        # ====== BACKGROUND ======
        self.bg_label = tk.Label(self.container)
        self.bg_label.place(relwidth=1, relheight=1)

        try:
            self.original_image = Image.open("checkin_bg.jpg")
        except:
            messagebox.showerror("Error", "checkin_bg.jpg not found!")
            self.root.destroy()
            return

        self.bg_photo = None
        self.update_background()

        # ====== CENTER FRAME ======
        self.form_frame = tk.Frame(self.container, bg="white", padx=40, pady=30)
        self.form_frame.place(relx=0.5, rely=0.5, anchor="center")

        self.build_form()
        self.root.bind("<Configure>", self.on_resize)
        self.root.mainloop()

    # ==============================
    # BUILD FORM
    # ==============================
    def build_form(self):
        tk.Label(
            self.form_frame,
            text="Guest Check In",
            font=("Segoe UI", 22, "bold"),
            bg="#0f172a",
            fg="white",
            pady=15,
            width=30
        ).grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # Labels and Entries
        labels = [
            "Guest Name",
            "Address",
            "Mobile No (11 digits)",
            "Check-In Date (DD-MM-YYYY)",
            "Days of Stay"
        ]

        self.entries = {}
        for i, text in enumerate(labels, start=1):
            tk.Label(self.form_frame, text=text, bg="white", font=("Segoe UI", 11)).grid(row=i, column=0, sticky="w", pady=8)
            entry = tk.Entry(self.form_frame, width=30, font=("Segoe UI", 11))
            entry.grid(row=i, column=1, pady=8, padx=10)
            self.entries[text] = entry
            if text == "Days of Stay":
                entry.bind("<KeyRelease>", lambda e: self.update_price_pending())

        # Room Category (between Days and Price per Day)
        tk.Label(self.form_frame, text="Room Category", bg="white", font=("Segoe UI", 11)).grid(row=6, column=0, sticky="w", pady=8)
        self.category_var = tk.StringVar(value="Deluxe")
        tk.OptionMenu(
            self.form_frame,
            self.category_var,
            *list(hotel_utils.ROOM_RANGES.keys()),
            command=lambda x: self.update_price_pending()
        ).grid(row=6, column=1, sticky="w", padx=10)

        # Price per Day (readonly)
        tk.Label(self.form_frame, text="Price per Day", bg="white", font=("Segoe UI", 11)).grid(row=7, column=0, sticky="w", pady=8)
        self.price_entry = tk.Entry(self.form_frame, width=30, font=("Segoe UI", 11), state="readonly")
        self.price_entry.grid(row=7, column=1, pady=8)

        # Paid
        tk.Label(self.form_frame, text="Paid Amount", bg="white").grid(row=8, column=0, sticky="w", pady=8)
        self.paid_entry = tk.Entry(self.form_frame)
        self.paid_entry.grid(row=8, column=1, pady=8)
        self.paid_entry.bind("<KeyRelease>", lambda e: self.update_price_pending())

        # Discount (%)
        tk.Label(self.form_frame, text="Discount (%)", bg="white").grid(row=9, column=0, sticky="w", pady=8)
        self.discount_entry = tk.Entry(self.form_frame)
        self.discount_entry.grid(row=9, column=1, pady=8)
        self.discount_entry.insert(0, "0")
        self.discount_entry.bind("<KeyRelease>", lambda e: self.update_price_pending())

        # Pending
        tk.Label(self.form_frame, text="Pending Amount", bg="white").grid(row=10, column=0, sticky="w", pady=8)
        self.pending_entry = tk.Entry(self.form_frame, state="readonly")
        self.pending_entry.grid(row=10, column=1, pady=8)

        # Payment Method
        tk.Label(self.form_frame, text="Payment Method", bg="white", font=("Segoe UI", 11)).grid(row=11, column=0, sticky="w", pady=8)
        self.payment_var = tk.StringVar(value="Cash")
        tk.OptionMenu(self.form_frame, self.payment_var, "Cash", "Card", "Mobile Banking").grid(row=11, column=1, sticky="w", padx=10)

        # Submit
        tk.Button(
            self.form_frame,
            text="Confirm Check In",
            font=("Segoe UI", 13, "bold"),
            bg="#2563eb",
            fg="white",
            width=22,
            height=2,
            bd=0,
            command=self.submit_checkin
        ).grid(row=12, column=0, columnspan=2, pady=20)

        # Initialize values
        self.update_price_pending()

    # ==============================
    # UPDATE PRICE, PENDING
    # ==============================
    def update_price_pending(self):
        try:
            days = int(self.entries["Days of Stay"].get())
        except:
            days = 0

        category = self.category_var.get()
        price_per_day = hotel_utils.PRICE_PER_DAY.get(category, 0)
        total = price_per_day * days

        # Update Price per Day
        self.price_entry.configure(state="normal")
        self.price_entry.delete(0, tk.END)
        self.price_entry.insert(0, str(price_per_day))
        self.price_entry.configure(state="readonly")

        # Paid and Discount
        try:
            paid = float(self.paid_entry.get())
        except:
            paid = 0
        try:
            discount_percent = float(self.discount_entry.get())
        except:
            discount_percent = 0

        discount_amount = total * discount_percent / 100
        pending = max(0, total - paid - discount_amount)

        # Update Pending field
        self.pending_entry.configure(state="normal")
        self.pending_entry.delete(0, tk.END)
        self.pending_entry.insert(0, str(pending))
        self.pending_entry.configure(state="readonly")

    # ==============================
    # BACKGROUND
    # ==============================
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

    # ==============================
    # SUBMIT
    # ==============================
    def submit_checkin(self):
        try:
            name = self.entries["Guest Name"].get()
            address = self.entries["Address"].get()
            phone = self.entries["Mobile No (11 digits)"].get()
            checkin_date = self.entries["Check-In Date (DD-MM-YYYY)"].get()
            days = int(self.entries["Days of Stay"].get())
            category = self.category_var.get()
            payment_method = self.payment_var.get()
            paid = float(self.paid_entry.get())
            discount_percent = float(self.discount_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for Days, Paid, or Discount")
            return

        room_no = hotel_utils.available_room(category)

        price_per_day = hotel_utils.PRICE_PER_DAY.get(category, 0)
        total_before_discount = price_per_day * days
        discount_amount = total_before_discount * discount_percent / 100
        total = max(0, total_before_discount - discount_amount)

        if paid > total:
            messagebox.showerror("Error", "Paid amount cannot exceed total after discount")
            return

        hotel_db.add_guest(
            name,
            phone,
            address,
            category,
            room_no,
            days,
            price_per_day,
            discount_percent,
            total,
            paid,
            payment_method,
            checkin_date
        )

        messagebox.showinfo(
            "Success",
            f"Room {room_no} booked\nTotal after {discount_percent}% discount: {total}"
        )

        self.root.destroy()


if __name__ == "__main__":
    CheckInGUI()