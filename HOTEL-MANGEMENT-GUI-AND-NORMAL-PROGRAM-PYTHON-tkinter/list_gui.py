# list_gui.py
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import hotel_db

class GuestListGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Guest List")
        self.root.state("zoomed")

        # ===== CONTAINER =====
        self.container = tk.Frame(self.root)
        self.container.pack(fill="both", expand=True)

        # ===== BACKGROUND =====
        self.bg_label = tk.Label(self.container)
        self.bg_label.place(relwidth=1, relheight=1)

        try:
            self.original_image = Image.open("guestlist_bg.jpg")
        except:
            messagebox.showerror("Error", "guestlist_bg.jpg not found!")
            self.root.destroy()
            return

        self.bg_photo = None
        self.update_background()

        # ===== CENTER FRAME =====
        self.frame = tk.Frame(self.container, bg="white", padx=20, pady=20)
        self.frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            self.frame,
            text="Current Guest List",
            font=("Segoe UI", 22, "bold"),
            bg="#0f172a",
            fg="white",
            pady=15,
            width=40
        ).pack(pady=(0, 20))

        # ===== TREEVIEW =====
        self.columns = (
            "Name",
            "Phone",
            "Room No",
            "Room Category",
            "Days",
            "Price per Day",
            "Discount (%)",
            "Total",
            "Paid",
            "Pending",
            "Status",
            "Check-In",
            "Check-Out"
        )

        self.tree_frame = tk.Frame(self.frame)
        self.tree_frame.pack(fill="both", expand=True)

        self.tree_scroll_y = tk.Scrollbar(self.tree_frame)
        self.tree_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

        self.tree_scroll_x = tk.Scrollbar(self.tree_frame, orient=tk.HORIZONTAL)
        self.tree_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)

        self.tree = ttk.Treeview(
            self.tree_frame,
            columns=self.columns,
            show="headings",
            yscrollcommand=self.tree_scroll_y.set,
            xscrollcommand=self.tree_scroll_x.set
        )
        self.tree.pack(fill="both", expand=True)

        self.tree_scroll_y.config(command=self.tree.yview)
        self.tree_scroll_x.config(command=self.tree.xview)

        for col in self.columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120, anchor="center", stretch=True)

        # Load initial guest data
        self.load_data()

        # ===== Clear Payment Button =====
        tk.Button(
            self.frame,
            text="💳 Clear Guest Payment",
            font=("Segoe UI", 12, "bold"),
            bg="#16a34a",
            fg="white",
            command=self.clear_guest_payment
        ).pack(pady=10)

        self.root.bind("<Configure>", self.on_resize)

    # ===== LOAD DATA =====
    def load_data(self):
        guests = hotel_db.get_all_guests()

        # Clear tree
        for row in self.tree.get_children():
            self.tree.delete(row)

        # Insert fresh data
        for guest in guests:
            (name, phone, room, category, days,
             price_per_day, discount_percent,
             total, paid, pending, status,
             checkin, checkout) = guest

            self.tree.insert("", "end", values=(name, phone, room, category, days,
                                                price_per_day, discount_percent,
                                                total, paid, pending, status,
                                                checkin, checkout))

    # ===== CLEAR GUEST PAYMENT =====
    def clear_guest_payment(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a guest row first!")
            return

        room_no = self.tree.item(selected[0])["values"][2]  # Room No column
        room_no = int(room_no)

        pending = hotel_db.get_pending_amount(room_no)
        if pending <= 0:
            messagebox.showinfo("Info", f"Guest in room {room_no} has no pending payment.")
            return

        confirm = messagebox.askyesno(
            "Confirm",
            f"Pending amount for room {room_no} is {pending}.\nDo you want to clear it?"
        )
        if confirm:
            hotel_db.clear_pending_payment(room_no)
            messagebox.showinfo("Success", f"Pending payment for room {room_no} cleared!")
            self.load_data()  # Refresh guest list

    # ===== BACKGROUND =====
    def update_background(self):
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        if width < 1 or height < 1:
            return
        resized = self.original_image.resize((width, height), Image.Resampling.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(resized)
        self.bg_label.config(image=self.bg_photo)

    # ===== DYNAMIC FRAME RESIZE =====
    def on_resize(self, event):
        self.update_background()
        max_width = int(self.root.winfo_width() * 0.9)
        self.frame.config(width=max_width)

    # ===== RUN METHOD =====
    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    GuestListGUI().run()