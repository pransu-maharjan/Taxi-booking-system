
import tkinter as tk
from tkinter import messagebox, ttk


class CustomerView:

    def __init__(self, app):
        self.app = app

    def show_customer_options(self):
        self.app.clear_page()

        tk.Label(
            self.app.main_frame,
            text="CUSTOMER",
            font=("Arial", 30, "bold"),
            bg="white",
            fg="#193653"
        ).pack(pady=(100, 20))

        tk.Label(
            self.app.main_frame,
            text="Choose an option to continue",
            font=("Arial", 14),
            bg="white",
            fg="gray"
        ).pack(pady=10)

        self.app.make_button(
            self.app.main_frame,
            "Login",
            self.app.show_login_form,
            width=25
        ).pack(pady=15)

        self.app.make_button(
            self.app.main_frame,
            "Register",
            self.app.customer_register,
            bg="#F4C430",
            fg="black",
            width=25
        ).pack(pady=15)

        self.app.make_button(
            self.app.main_frame,
            "Back to Home",
            self.app.create_home_page,
            bg="#DDDDDD",
            fg="black",
            width=25
        ).pack(pady=15)

# customer registration form
    def show_registration(self):
        self.app.clear_page()

        tk.Label(
            self.app.main_frame,
            text="CUSTOMER REGISTRATION",
            font=("Arial", 25, "bold"),
            bg="white",
            fg="#193653"
        ).pack(pady=25)

        self.app.entries = {}

        fields = [
            "Full Name",
            "Address",
            "Phone Number",
            "Email",
            "Password"
        ]

        for field in fields:
            tk.Label(
                self.app.main_frame,
                text=field,
                font=("Arial", 12),
                bg="white",
                fg="black"
            ).pack(pady=5)

            entry = tk.Entry(
                self.app.main_frame,
                font=("Arial", 13),
                width=30,
                show="*" if field == "Password" else "",
                bg="white",
                fg="black",
                insertbackground="black",
                relief="solid",
                bd=1
            )

            entry.pack(pady=5, ipady=5)
            self.app.entries[field] = entry

        self.app.make_button(
            self.app.main_frame,
            "Register",
            self.app.save_customer,
            font=("Arial", 13, "bold"),
            width=20
        ).pack(pady=20)

        self.app.make_button(
            self.app.main_frame,
            "Back",
            self.app.customer_login,
            bg="#DDDDDD",
            fg="black",
            font=("Arial", 12),
            width=20,
            pady=6
        ).pack()

# customer login form
    def show_login_form(self):
        self.app.clear_page()

        tk.Label(
            self.app.main_frame,
            text="CUSTOMER LOGIN",
            font=("Arial", 25, "bold"),
            bg="white",
            fg="#193653"
        ).pack(pady=(40, 30))

        login_frame = tk.Frame(
            self.app.main_frame,
            bg="white",
            padx=35,
            pady=30,
            highlightbackground="#193653",
            highlightthickness=1
        )
        login_frame.pack()

        self.app.login_entries = {}

        for field in ["Email", "Password"]:
            tk.Label(
                login_frame,
                text=field,
                font=("Arial", 12, "bold"),
                bg="white",
                fg="#193653",
                anchor="w"
            ).pack(fill="x", pady=(10, 5))

            entry = tk.Entry(
                login_frame,
                font=("Arial", 13),
                width=32,
                show="*" if field == "Password" else "",
                bg="white",
                fg="black",
                insertbackground="black",
                highlightthickness=1,
                highlightbackground="#193653",
                highlightcolor="#F4C430",
                relief="flat"
            )

            entry.pack(ipady=8, pady=(0, 10))
            self.app.login_entries[field] = entry

        self.app.make_button(
            self.app.main_frame,
            "Login",
            self.app.verify_customer,
            width=20
        ).pack(pady=20)

        self.app.make_button(
            self.app.main_frame,
            "Back",
            self.app.customer_login,
            bg="#DDDDDD",
            fg="black",
            width=20
        ).pack()

# customer dashboard after successful login
    def show_customer_dashboard(self):
        self.app.clear_page()

        tk.Label(
            self.app.main_frame,
            text=f"Welcome, {self.app.current_customer_name}!",
            font=("Arial", 25, "bold"),
            bg="white",
            fg="#193653"
        ).pack(pady=60)

        self.app.make_button(
            self.app.main_frame,
            "Book a Taxi",
            self.app.customer_booking,
            width=25
        ).pack(pady=12)

        self.app.make_button(
            self.app.main_frame,
            "View My Bookings",
            self.app.view_my_bookings,
            width=25
        ).pack(pady=12)

        self.app.make_button(
            self.app.main_frame,
            "Logout",
            self.app.logout,
            bg="#DDDDDD",
            fg="black",
            width=25
        ).pack(pady=12)

# customer booking form
    def show_booking_form(self):
        self.app.clear_page()

        tk.Label(
            self.app.main_frame,
            text="BOOK A TAXI",
            font=("Arial", 25, "bold"),
            bg="white",
            fg="#193653"
        ).pack(pady=25)

        self.app.booking_entries = {}

        fields = [
            "Pickup Location",
            "Drop-off Location",
            "Booking Date (YYYY-MM-DD)",
            "Booking Time (HH:MM:SS)"
        ]

        for field in fields:
            tk.Label(
                self.app.main_frame,
                text=field,
                font=("Arial", 12),
                bg="white",
                fg="black"
            ).pack(pady=5)

            entry = tk.Entry(
                self.app.main_frame,
                font=("Arial", 13),
                width=30
            )

            entry.pack(pady=5)
            self.app.booking_entries[field] = entry

        self.app.make_button(
            self.app.main_frame,
            "Confirm Booking",
            self.app.save_booking,
            width=20
        ).pack(pady=20)

        self.app.make_button(
            self.app.main_frame,
            "Back to Dashboard",
            self.app.customer_dashboard,
            bg="#DDDDDD",
            fg="black",
            width=20
        ).pack()

# customer view bookings
    def show_my_bookings(self, bookings):
        self.app.clear_page()

        tk.Label(
            self.app.main_frame,
            text="MY BOOKINGS",
            font=("Arial", 25, "bold"),
            bg="white",
            fg="#193653"
        ).pack(pady=25)

        if not bookings:
            tk.Label(
                self.app.main_frame,
                text="No bookings found.",
                font=("Arial", 14),
                bg="white",
                fg="gray"
            ).pack(pady=30)

        else:
            list_frame = tk.Frame(
                self.app.main_frame,
                bg="white"
            )
            list_frame.pack(
                fill="both",
                expand=True,
                padx=20,
                pady=15
            )

            self.booking_table = ttk.Treeview(
                list_frame,
                columns=(
                    "booking_id",
                    "pickup",
                    "dropoff",
                    "date",
                    "time",
                    "status",
                    "driver",
                ),
                show="headings",
                selectmode="browse",
                height=min(12, len(bookings)),
            )
            columns = (
                ("booking_id", "Booking ID", 80),
                ("pickup", "Pickup", 120),
                ("dropoff", "Drop-off", 120),
                ("date", "Date", 100),
                ("time", "Time", 85),
                ("status", "Status", 95),
                ("driver", "Driver Name", 140),
            )
            for column, heading, width in columns:
                self.booking_table.heading(column, text=heading)
                self.booking_table.column(
                    column,
                    width=width,
                    anchor="center",
                )

            scrollbar = ttk.Scrollbar(
                list_frame,
                orient="vertical",
                command=self.booking_table.yview,
            )
            self.booking_table.configure(yscrollcommand=scrollbar.set)
            self.booking_table.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")

            for booking in bookings:
                (
                    booking_id,
                    pickup,
                    dropoff,
                    booking_date,
                    booking_time,
                    status,
                    driver_name,
                ) = booking

                self.booking_table.insert(
                    "",
                    "end",
                    iid=str(booking_id),
                    values=(
                        booking_id,
                        pickup,
                        dropoff,
                        booking_date,
                        booking_time,
                        status,
                        driver_name if driver_name is not None else "Not Assigned",
                    ),
                )

            self.app.make_button(
                self.app.main_frame,
                "Cancel Selected Booking",
                self.cancel_selected_booking,
                bg="#B22222",
                width=30
            ).pack(pady=15)

        self.app.make_button(
            self.app.main_frame,
            "Back to Dashboard",
            self.app.customer_dashboard,
            bg="#DDDDDD",
            fg="black",
            width=25
        ).pack(pady=10)

    def cancel_selected_booking(self):
        selected = self.booking_table.selection()
        if not selected:
            messagebox.showerror(
                "Error",
                "Please select a booking first."
            )
            return

        booking_id = int(selected[0])
        confirm = messagebox.askyesno(
            "Confirm Cancellation",
            "Are you sure you want to cancel this booking?"
        )
        if not confirm:
            return

        success, message = self.app.booking_controller.cancel_booking(
            booking_id,
            self.app.current_customer_id
        )
        if not success:
            messagebox.showerror("Error", message)
            return

        messagebox.showinfo("Success", message)
        bookings = self.app.booking_controller.view_bookings(
            self.app.current_customer_id
        )
        if bookings is None:
            messagebox.showerror(
                "Error",
                "Unable to retrieve your bookings."
            )
            return

        self.show_my_bookings(bookings)
