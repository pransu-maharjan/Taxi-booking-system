
import tkinter as tk
from tkinter import ttk, messagebox


class DriverView:

    def __init__(self, app):
        self.app = app

    def show_driver_login(self):
        self.app.clear_page()

        tk.Label(
            self.app.main_frame,
            text="DRIVER LOGIN",
            font=("Arial", 25, "bold"),
            bg="white",
            fg="#193653"
        ).pack(pady=40)

        self.app.driver_entries = {}

        form_frame = tk.Frame(
            self.app.main_frame,
            bg="white"
        )
        form_frame.pack(pady=20)

        for i, field in enumerate(["Email", "Password"]):
            tk.Label(
                form_frame,
                text=field,
                font=("Arial", 13, "bold"),
                bg="white",
                fg="#193653",
                width=12,
                anchor="w"
            ).grid(row=i, column=0, padx=10, pady=15)

            entry = tk.Entry(
                form_frame,
                font=("Arial", 13),
                width=30,
                bg="white",
                fg="black",
                insertbackground="black",
                relief="solid",
                bd=1,
                show="*" if field == "Password" else ""
            )

            entry.grid(
                row=i,
                column=1,
                padx=10,
                pady=15,
                ipady=7
            )

            self.app.driver_entries[field] = entry

        self.app.make_button(
            self.app.main_frame,
            "Login",
            self.app.verify_driver,
            width=20
        ).pack(pady=20)

        self.app.make_button(
            self.app.main_frame,
            "Back to Home",
            self.app.create_home_page,
            bg="#DDDDDD",
            fg="black",
            width=20
        ).pack(pady=10)

    # DRIVER DASHBOARD
    def show_driver_dashboard(self):
        self.app.clear_page()

        tk.Label(
            self.app.main_frame,
            text=f"Welcome, {self.app.current_driver_name}!",
            font=("Arial", 25, "bold"),
            bg="white",
            fg="#193653"
        ).pack(pady=60)

        self.app.make_button(
            self.app.main_frame,
            "View Assigned Trips",
            self.app.view_assigned_trips,
            width=25
        ).pack(pady=15)

        self.app.make_button(
            self.app.main_frame,
            "Logout",
            self.app.driver_logout,
            bg="#DDDDDD",
            fg="black",
            width=25
        ).pack(pady=15)

    # DRIVER VIEW ASSIGNED TRIPS
    def show_assigned_trips(self, trips):

        self.app.clear_page()

        tk.Label(
            self.app.main_frame,
            text="MY ASSIGNED TRIPS",
            font=("Arial", 25, "bold"),
            bg="white",
            fg="#193653"
        ).pack(pady=25)

        if not trips:
            tk.Label(
                self.app.main_frame,
                text="No assigned trips found.",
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

            trip_table = ttk.Treeview(
                list_frame,
                columns=(
                    "booking_id",
                    "customer",
                    "pickup",
                    "dropoff",
                    "date",
                    "time",
                    "status"
                ),
                show="headings",
                height=min(12, len(trips))
            )

            columns = (
                ("booking_id", "Booking ID", 80),
                ("customer", "Customer Name", 140),
                ("pickup", "Pickup", 120),
                ("dropoff", "Drop-off", 120),
                ("date", "Date", 100),
                ("time", "Time", 85),
                ("status", "Status", 95)
            )

            for column, heading, width in columns:
                trip_table.heading(column, text=heading)
                trip_table.column(
                    column,
                    width=width,
                    anchor="center"
                )

            scrollbar = ttk.Scrollbar(
                list_frame,
                orient="vertical",
                command=trip_table.yview
            )

            trip_table.configure(
                yscrollcommand=scrollbar.set
            )

            trip_table.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")

            # DISPLAY TRIPS
            for trip in trips:

                (
                    booking_id,
                    customer_name,
                    pickup,
                    dropoff,
                    booking_date,
                    booking_time,
                    status
                ) = trip

                trip_table.insert(
                    "",
                    "end",
                    values=(
                        booking_id,
                        customer_name,
                        pickup,
                        dropoff,
                        booking_date,
                        booking_time,
                        status
                    )
                )

            # GET SELECTED RIDE
            def get_selected_ride():

                selected = trip_table.selection()

                if not selected:
                    messagebox.showwarning(
                        "Select Ride",
                        "Please select a ride first."
                    )
                    return None

                values = trip_table.item(
                    selected[0], "values"
                )

                return int(values[0]), values[6]

            # ACCEPT RIDE
            def accept_selected_ride():

                selected = get_selected_ride()

                if selected is None:
                    return

                booking_id, status = selected

                if status != "Assigned":
                    messagebox.showwarning(
                        "Invalid Action",
                        "Only assigned rides can be accepted."
                    )
                    return

                self.app.accept_driver_ride(booking_id)

            # COMPLETE RIDE
            def complete_selected_ride():

                selected = get_selected_ride()

                if selected is None:
                    return

                booking_id, status = selected

                if status != "Accepted":
                    messagebox.showwarning(
                        "Invalid Action",
                        "You must accept the ride before completing it."
                    )
                    return

                self.app.complete_driver_ride(booking_id)

            # ACTION BUTTONS
            button_frame = tk.Frame(
                self.app.main_frame,
                bg="white"
            )
            button_frame.pack(pady=15)

            self.app.make_button(
                button_frame,
                "Accept Ride",
                accept_selected_ride,
                bg="#2196F3",
                fg="white",
                width=18
            ).pack(side="left", padx=10)

            self.app.make_button(
                button_frame,
                "Complete Ride",
                complete_selected_ride,
                bg="#2E8B57",
                fg="white",
                width=18
            ).pack(side="left", padx=10)

        # BACK TO DASHBOARD
        self.app.make_button(
            self.app.main_frame,
            "Back to Dashboard",
            self.app.driver_dashboard,
            bg="#DDDDDD",
            fg="black",
            width=25
        ).pack(pady=15)
