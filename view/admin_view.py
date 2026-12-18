
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk


class AdminView:

    def __init__(self, app):
        self.app = app

    # ADMIN LOGIN
    def show_admin_login(self):
        self.app.clear_page()

        tk.Label(
            self.app.main_frame,
            text="GO_RIDE",
            font=("Arial", 18, "bold"),
            bg="white",
            fg="#D6A800"
        ).pack(pady=(25, 5))

        tk.Label(
            self.app.main_frame,
            text="ADMIN LOGIN",
            font=("Arial", 25, "bold"),
            bg="white",
            fg="#193653"
        ).pack(pady=20)

        form_frame = tk.Frame(
            self.app.main_frame,
            bg="white"
        )
        form_frame.pack(pady=20)

        tk.Label(
            form_frame,
            text="Email Address:",
            font=("Arial", 13, "bold"),
            bg="white",
            fg="#193653",
            width=14,
            anchor="w"
        ).grid(row=0, column=0, padx=10, pady=15)

        self.admin_email = tk.Entry(
            form_frame,
            font=("Arial", 13),
            width=30,
            relief="solid",
            bd=1
        )
        self.admin_email.grid(
            row=0, column=1, padx=10, pady=15, ipady=6
        )

        tk.Label(
            form_frame,
            text="Password:",
            font=("Arial", 13, "bold"),
            bg="white",
            fg="#193653",
            width=14,
            anchor="w"
        ).grid(row=1, column=0, padx=10, pady=15)

        self.admin_password = tk.Entry(
            form_frame,
            font=("Arial", 13),
            width=30,
            show="*",
            relief="solid",
            bd=1
        )
        self.admin_password.grid(
            row=1, column=1, padx=10, pady=15, ipady=6
        )

        self.app.make_button(
            self.app.main_frame,
            "Login",
            self.app.verify_admin_login,
            bg="#193653",
            fg="white",
            width=20
        ).pack(pady=20)

        self.app.make_button(
            self.app.main_frame,
            "Back to Home",
            self.app.create_home_page,
            bg="#E8EDF2",
            fg="#193653",
            width=20
        ).pack(pady=10)

    # ADMIN DASHBOARD
    def show_admin_dashboard(self):
        self.app.clear_page()

        tk.Label(
            self.app.main_frame,
            text="GO_RIDE",
            font=("Arial", 18, "bold"),
            bg="white",
            fg="#D6A800"
        ).pack(pady=(25, 5))

        tk.Label(
            self.app.main_frame,
            text="ADMIN DASHBOARD",
            font=("Arial", 26, "bold"),
            bg="white",
            fg="#193653"
        ).pack(pady=10)

        tk.Label(
            self.app.main_frame,
            text="Manage bookings and driver assignments",
            font=("Arial", 12),
            bg="white",
            fg="#777777"
        ).pack(pady=(0, 20))

        dashboard_frame = tk.Frame(
            self.app.main_frame,
            bg="#F4F6F8",
            padx=50,
            pady=25
        )
        dashboard_frame.pack(pady=10)

        tk.Label(
            dashboard_frame,
            text="Booking Management",
            font=("Arial", 16, "bold"),
            bg="#F4F6F8",
            fg="#193653"
        ).pack(pady=10)

        self.app.make_button(
            dashboard_frame,
            "View All Bookings",
            self.app.show_all_bookings_page,
            bg="#193653",
            fg="white",
            width=25
        ).pack(pady=10)

        self.app.make_button(
            dashboard_frame,
            "View Customers",
            self.app.view_all_customers,
            bg="#193653",
            fg="white",
            width=25
        ).pack(pady=10)

        self.app.make_button(
            dashboard_frame,
            "View Drivers",
            self.app.view_all_drivers,
            bg="#193653",
            fg="white",
            width=25
        ).pack(pady=10)

        self.app.make_button(
            dashboard_frame,
            "Logout",
            self.app.create_home_page,
            bg="#E0E5EA",
            fg="#193653",
            width=25
        ).pack(pady=10)

    # VIEW ALL BOOKINGS IN TABLE FORMAT
    def show_all_bookings(self, bookings):
        self.app.clear_page()

        tk.Label(
            self.app.main_frame,
            text="BOOKING MANAGEMENT",
            font=("Arial", 23, "bold"),
            bg="white",
            fg="#193653"
        ).pack(pady=(20, 5))

        tk.Label(
            self.app.main_frame,
            text="View and manage all customer bookings",
            font=("Arial", 11),
            bg="white",
            fg="#777777"
        ).pack(pady=(0, 15))

        if not bookings:
            tk.Label(
                self.app.main_frame,
                text="No bookings available.",
                font=("Arial", 13),
                bg="#F4F6F8",
                fg="#777777",
                padx=20,
                pady=25
            ).pack(pady=25)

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
                    "customer_id",
                    "pickup",
                    "dropoff",
                    "date",
                    "time",
                    "status",
                    "driver"
                ),
                show="headings",
                selectmode="browse",
                height=min(12, len(bookings))
            )

            columns = (
                ("booking_id", "Booking ID", 80),
                ("customer_id", "Customer ID", 90),
                ("pickup", "Pickup", 120),
                ("dropoff", "Drop-off", 120),
                ("date", "Date", 100),
                ("time", "Time", 85),
                ("status", "Status", 95),
                ("driver", "Driver Name", 140)
            )

            for column, heading, width in columns:
                self.booking_table.heading(
                    column,
                    text=heading
                )
                self.booking_table.column(
                    column,
                    width=width,
                    anchor="center"
                )

            scrollbar = ttk.Scrollbar(
                list_frame,
                orient="vertical",
                command=self.booking_table.yview
            )

            self.booking_table.configure(
                yscrollcommand=scrollbar.set
            )

            self.booking_table.pack(
                side="left",
                fill="both",
                expand=True
            )
            scrollbar.pack(side="right", fill="y")

            for booking in bookings:
                (
                    booking_id,
                    customer_id,
                    pickup,
                    dropoff,
                    date,
                    time,
                    status,
                    driver_name
                ) = booking

                self.booking_table.insert(
                    "",
                    "end",
                    iid=str(booking_id),
                    values=(
                        booking_id,
                        customer_id,
                        pickup,
                        dropoff,
                        date,
                        time,
                        status,
                        driver_name if driver_name is not None
                        else "Not Assigned"
                    )
                )

            self.app.make_button(
                self.app.main_frame,
                "Assign Selected Booking",
                self.assign_selected_booking,
                bg="#193653",
                fg="white",
                width=25
            ).pack(pady=12)

        self.app.make_button(
            self.app.main_frame,
            "Back to Dashboard",
            self.show_admin_dashboard,
            bg="#E8EDF2",
            fg="#193653",
            width=22
        ).pack(pady=12)

    # ASSIGN SELECTED BOOKING
    def assign_selected_booking(self):
        selected = self.booking_table.selection()

        if not selected:
            messagebox.showerror(
                "Error",
                "Please select a booking first."
            )
            return

        booking_id = selected[0]
        booking = self.booking_table.item(
            booking_id,
            "values"
        )

        if booking[6] != "Pending" or booking[7] != "Not Assigned":
            messagebox.showerror(
                "Error",
                "Only pending, unassigned bookings can be assigned."
            )
            return

        self.show_assign_driver_page(int(booking_id))

    # SHOW DRIVER SELECTION FOR A BOOKING
    def show_assign_driver_page(self, booking_id):
        drivers = self.app.booking_controller.get_all_drivers()

        if drivers is None:
            messagebox.showerror(
                "Error",
                "Unable to retrieve drivers."
            )
            return

        self.app.clear_page()

        self.selected_booking_id = booking_id

        tk.Label(
            self.app.main_frame,
            text="GO_RIDE",
            font=("Arial", 18, "bold"),
            bg="white",
            fg="#D6A800"
        ).pack(pady=(25, 5))

        tk.Label(
            self.app.main_frame,
            text="ASSIGN DRIVER",
            font=("Arial", 23, "bold"),
            bg="white",
            fg="#193653"
        ).pack(pady=15)

        form_frame = tk.Frame(
            self.app.main_frame,
            bg="#F4F6F8",
            padx=50,
            pady=30
        )
        form_frame.pack(pady=20)

        tk.Label(
            form_frame,
            text=f"Booking ID: {booking_id}",
            font=("Arial", 14, "bold"),
            bg="#F4F6F8",
            fg="#193653"
        ).pack(pady=15)

        tk.Label(
            form_frame,
            text="Select Driver",
            font=("Arial", 12, "bold"),
            bg="#F4F6F8",
            fg="#193653"
        ).pack(pady=8)

        if drivers:
            table_container = tk.Frame(
                form_frame,
                bg="#F4F6F8"
            )
            table_container.pack(
                fill="both",
                expand=True,
                pady=10
            )

            self.driver_table = ttk.Treeview(
                table_container,
                columns=("name", "phone"),
                show="headings",
                selectmode="browse",
                height=min(6, len(drivers))
            )

            self.driver_table.heading(
                "name",
                text="Driver Name"
            )
            self.driver_table.heading(
                "phone",
                text="Phone"
            )

            self.driver_table.column(
                "name",
                width=220,
                anchor="w"
            )
            self.driver_table.column(
                "phone",
                width=140,
                anchor="center"
            )

            driver_scrollbar = ttk.Scrollbar(
                table_container,
                orient="vertical",
                command=self.driver_table.yview
            )

            self.driver_table.configure(
                yscrollcommand=driver_scrollbar.set
            )

            self.driver_table.pack(
                side="left",
                fill="both",
                expand=True
            )
            driver_scrollbar.pack(
                side="right",
                fill="y"
            )

            for driver_id, name, phone in drivers:
                self.driver_table.insert(
                    "",
                    "end",
                    iid=str(driver_id),
                    values=(name, phone)
                )

            self.app.make_button(
                form_frame,
                "Assign Selected Driver",
                self.assign_selected_driver,
                bg="#193653",
                fg="white",
                width=20
            ).pack(pady=15)

        else:
            tk.Label(
                form_frame,
                text="No drivers available.",
                font=("Arial", 12),
                bg="#F4F6F8",
                fg="red"
            ).pack(pady=15)

        self.app.make_button(
            self.app.main_frame,
            "Back to All Bookings",
            self.app.show_all_bookings_page,
            bg="#E8EDF2",
            fg="#193653",
            width=22
        ).pack(pady=15)

    # ASSIGN SELECTED DRIVER
    def assign_selected_driver(self):
        selected_driver = self.driver_table.selection()

        if not selected_driver:
            messagebox.showerror(
                "Error",
                "Please select a driver."
            )
            return

        driver_id = int(selected_driver[0])

        success, message = self.app.booking_controller.assign_driver(
            self.selected_booking_id,
            driver_id
        )

        if not success:
            messagebox.showerror("Error", message)
            return

        messagebox.showinfo("Success", message)

        bookings = self.app.booking_controller.view_all_bookings()

        if bookings is None:
            messagebox.showerror(
                "Error",
                "Unable to retrieve updated bookings."
            )
            return

        self.show_all_bookings(bookings)

    # VIEW CUSTOMERS AND DRIVERS IN TABLE FORMAT
    def show_records(self, title, columns, records):
        self.app.clear_page()

        tk.Label(
            self.app.main_frame,
            text="GO_RIDE",
            font=("Arial", 18, "bold"),
            bg="white",
            fg="#D6A800"
        ).pack(pady=(20, 5))

        tk.Label(
            self.app.main_frame,
            text=title,
            font=("Arial", 23, "bold"),
            bg="white",
            fg="#193653"
        ).pack(pady=15)

        table_frame = tk.Frame(
            self.app.main_frame,
            bg="white"
        )
        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=12
        )

        for column in columns:
            table.heading(column, text=column)
            table.column(
                column,
                width=150,
                anchor="center"
            )

        vertical_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=table.yview
        )

        horizontal_scrollbar = ttk.Scrollbar(
            self.app.main_frame,
            orient="horizontal",
            command=table.xview
        )

        table.configure(
            yscrollcommand=vertical_scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set
        )

        table.pack(
            side="left",
            fill="both",
            expand=True
        )

        vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

        horizontal_scrollbar.pack(
            fill="x",
            padx=25
        )

        for record in records:
            table.insert(
                "",
                "end",
                values=record
            )

        if not records:
            tk.Label(
                self.app.main_frame,
                text="No records found.",
                font=("Arial", 13),
                bg="white",
                fg="gray"
            ).pack(pady=10)

        self.app.make_button(
            self.app.main_frame,
            "Back to Admin Dashboard",
            self.show_admin_dashboard,
            bg="#E8EDF2",
            fg="#193653",
            width=25
        ).pack(pady=20)
