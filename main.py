
import tkinter as tk
import re
from tkinter import messagebox
from datetime import datetime

from view.home_view import HomeView
from view.customer_view import CustomerView
from view.driver_view import DriverView
from view.admin_view import AdminView

from controller.admin_controller import AdminController
from controller.customer_controller import CustomerController
from controller.driver_controller import DriverController
from controller.booking_controller import BookingController

from model.database import connect_db

class TaxiBookingSystem:

    def __init__(self, root):
        self.root = root
        self.root.title("GO_Ride Taxi Booking System")
        self.root.geometry("1000x700")
        self.root.configure(bg="white")
        
        self.current_customer_id = None
        self.current_customer_name = None
        self.current_driver_id = None
        self.current_driver_name = None

        self.home_view = HomeView(self)
        self.customer_view = CustomerView(self)
        self.driver_view = DriverView(self)
        self.admin_view = AdminView(self)

        self.customer_controller = CustomerController(self)
        self.driver_controller = DriverController(self)
        self.booking_controller = BookingController()
        self.admin_controller = AdminController(self)

        self.create_home_page()

    # CLEAR PAGE
    def clear_page(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        self.main_frame = tk.Frame(self.root, bg="white")
        self.main_frame.pack(fill="both", expand=True)

    # BUTTON DESIGN
    def make_button(self, parent, text, command, bg="#193653",
                    fg="white", font=("Arial", 14, "bold"),
                    width=25, pady=10):

        btn = tk.Label(
            parent,
            text=text,
            font=font,
            bg=bg,
            fg=fg,
            width=width,
            pady=pady,
            cursor="hand2"
        )

        btn.bind("<Button-1>", lambda e: command())
        btn.bind("<Enter>", lambda e: btn.config(bg="#F4C430", fg="black"))
        btn.bind("<Leave>", lambda e: btn.config(bg=bg, fg=fg))

        return btn

    # EMAIL VALIDATION
    def validate_email(self, email):
        pattern = (
            r"^(?!.*\.\.)"
            r"[A-Za-z0-9](?:[A-Za-z0-9._%+-]*[A-Za-z0-9])?"
            r"@gmail\.com$"
        )

        return re.fullmatch(pattern, email, re.IGNORECASE) is not None

    # PASSWORD VALIDATION
    def validate_password(self, password):
        return 8 <= len(password) <= 10

    # HOME PAGE
    def create_home_page(self):
        self.home_view.show()

    # CUSTOMER LOGIN / REGISTER OPTIONS
    def customer_login(self):
        self.customer_view.show_customer_options()

    # CUSTOMER REGISTRATION
    def customer_register(self):
        self.customer_view.show_registration()

    # SAVE CUSTOMER
    def save_customer(self):
        name = self.entries["Full Name"].get().strip()
        address = self.entries["Address"].get().strip()
        phone = self.entries["Phone Number"].get().strip()
        email = self.entries["Email"].get().strip()
        password = self.entries["Password"].get()

        if not all([name, address, phone, email, password]):
            messagebox.showerror(
                "Error",
                "Please fill all fields."
            )
            return

        if not self.validate_email(email):
            messagebox.showerror(
                "Invalid Email",
                "Your email is incorrect."
            )
            return

        if not self.validate_password(password):
            messagebox.showerror(
                "Invalid Password",
                "Password should be 8 - 10 characters."
            )
            return

        success, message = self.customer_controller.register(
            name, address, phone, email, password
        )

        if success:
            messagebox.showinfo("Success", message)
            self.customer_login()
        else:
            messagebox.showerror("Registration Error", message)

    # CUSTOMER LOGIN FORM
    def show_login_form(self):
        self.customer_view.show_login_form()

    # VERIFY CUSTOMER LOGIN
    def verify_customer(self):
        email = self.login_entries["Email"].get().strip()
        password = self.login_entries["Password"].get()

        if not email or not password:
            messagebox.showerror(
                "Error",
                "Please enter email and password."
            )
            return

        if not self.validate_email(email):
            messagebox.showerror(
                "Invalid Email",
                "Your email is incorrect."
            )
            return

        if not self.validate_password(password):
            messagebox.showerror(
                "Invalid Password",
                "Password should be 8 - 10 characters."
            )
            return

        success, result = self.customer_controller.login(
            email, password
        )

        if success:
            self.current_customer_id, self.current_customer_name = result
            self.customer_dashboard()
        else:
            messagebox.showerror("Login Failed", result)

    # CUSTOMER DASHBOARD
    def customer_dashboard(self):
        self.customer_view.show_customer_dashboard()

    # CUSTOMER LOGOUT
    def logout(self):
        self.customer_controller.logout()

    # DRIVER LOGIN
    def driver_login(self):
        self.driver_view.show_driver_login()

    # VERIFY DRIVER LOGIN
    def verify_driver(self):
        email = self.driver_entries["Email"].get().strip()
        password = self.driver_entries["Password"].get()

        if not email or not password:
            messagebox.showerror(
                "Error",
                "Please enter email and password."
            )
            return

        if not self.validate_email(email):
            messagebox.showerror(
                "Invalid Email",
                "Your email is incorrect."
            )
            return

        if not self.validate_password(password):
            messagebox.showerror(
                "Invalid Password",
                "Password should be 8 - 10 characters."
            )
            return

        success, result = self.driver_controller.login(
            email, password
        )

        if success:
            self.current_driver_id, self.current_driver_name = result
            self.driver_dashboard()
        else:
            messagebox.showerror("Login Failed", result)

    # DRIVER DASHBOARD
    def driver_dashboard(self):
        self.driver_view.show_driver_dashboard()

    # VIEW ASSIGNED TRIPS
    def view_assigned_trips(self):
        trips = self.booking_controller.view_assigned_trips(
            self.current_driver_id
        )

        if trips is None:
            messagebox.showerror(
                "Error",
                "Unable to retrieve assigned trips."
            )
            self.driver_dashboard()
            return

        self.driver_view.show_assigned_trips(trips)


    # ACCEPT DRIVER RIDE
    def accept_driver_ride(self, booking_id):
        if self.current_driver_id is None:
            messagebox.showerror("Error", "Please log in as a driver.")
            return

        success, message = self.booking_controller.accept_ride(
            booking_id,
            self.current_driver_id
        )

        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)

        # Refresh the assigned trips
        self.view_assigned_trips()

    # COMPLETE DRIVER RIDE
    def complete_driver_ride(self, booking_id):
        if self.current_driver_id is None:
            messagebox.showerror("Error", "Please log in as a driver.")
            return

        success, message = self.booking_controller.complete_ride(
            booking_id,
            self.current_driver_id
        )

        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)

        # Refresh the assigned trips
        self.view_assigned_trips()


    # DRIVER LOGOUT
    def driver_logout(self):
        self.driver_controller.logout()

    # ADMIN LOGIN
    def admin_login(self):
        self.admin_view.show_admin_login()

    # VERIFY ADMIN LOGIN
    def verify_admin_login(self):

        email = self.admin_view.admin_email.get().strip()
        password = self.admin_view.admin_password.get()

        if not email or not password:
            messagebox.showerror(
                "Error",
                "Please enter email and password."
            )
            return

        if self.admin_controller.login(email, password):
            messagebox.showinfo(
                "Success",
                "Admin login successful!"
            )
            self.admin_view.show_admin_dashboard()
        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid email or password."
            )

    # VIEW ALL BOOKINGS
    def show_all_bookings_page(self):
        bookings = self.booking_controller.view_all_bookings()

        if bookings is None:
            messagebox.showerror(
                "Error",
                "Unable to retrieve bookings."
            )
            self.admin_view.show_admin_dashboard()
            return

        self.admin_view.show_all_bookings(bookings)

    # VIEW ALL CUSTOMERS
    def view_all_customers(self):
        connection = None
        cursor = None

        try:
            connection = connect_db()

            if connection is None:
                messagebox.showerror(
                    "Error",
                    "Database connection failed."
                )
                return

            cursor = connection.cursor()

            cursor.execute("""
                SELECT customer_id, name, address, phone, email
                FROM customers
            """)

            customers = cursor.fetchall()

            self.admin_view.show_records(
                "REGISTERED CUSTOMERS",
                ["Customer ID", "Name", "Address", "Phone", "Email"],
                customers
            )

        except Exception as e:
            messagebox.showerror("Error", str(e))

        finally:
            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # VIEW ALL DRIVERS
    def view_all_drivers(self):
        connection = None
        cursor = None

        try:
            connection = connect_db()

            if connection is None:
                messagebox.showerror(
                    "Error",
                    "Database connection failed."
                )
                return

            cursor = connection.cursor()

            cursor.execute("""
                SELECT driver_id, name, phone, email
                FROM drivers
            """)

            drivers = cursor.fetchall()

            self.admin_view.show_records(
                "REGISTERED DRIVERS",
                ["Driver ID", "Name", "Phone", "Email"],
                drivers
            )

        except Exception as e:
            messagebox.showerror("Error", str(e))

        finally:
            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # SHOW ASSIGN DRIVER PAGE
    def show_assign_driver_page(self):
        bookings = self.booking_controller.view_all_bookings()
        drivers = self.booking_controller.get_all_drivers()

        if bookings is None or drivers is None:
            messagebox.showerror(
                "Error",
                "Unable to retrieve bookings or drivers."
            )
            return

        self.admin_view.show_assign_driver_page(
            bookings,
            drivers
        )

    # ASSIGN DRIVER TO BOOKING
    def assign_driver_to_booking(self, booking_id, driver_id):

        success, message = self.booking_controller.assign_driver(
            booking_id,
            driver_id
        )

        if success:
            messagebox.showinfo("Success", message)
            self.show_assign_driver_page()
        else:
            messagebox.showerror("Error", message)

    # CUSTOMER BOOKING
    def customer_booking(self):
        self.customer_view.show_booking_form()

    # SAVE BOOKING
    def save_booking(self):
        customer_id = self.current_customer_id

        pickup = self.booking_entries["Pickup Location"].get().strip()
        dropoff = self.booking_entries["Drop-off Location"].get().strip()

        booking_date = self.booking_entries[
            "Booking Date (YYYY-MM-DD)"
        ].get().strip()

        booking_time = self.booking_entries[
            "Booking Time (HH:MM:SS)"
        ].get().strip()

        if not all([pickup, dropoff, booking_date, booking_time]):
            messagebox.showerror(
                "Error",
                "Please fill all fields."
            )
            return

        try:
            datetime.strptime(booking_date, "%Y-%m-%d")
            datetime.strptime(booking_time, "%H:%M:%S")

        except ValueError:
            messagebox.showerror(
                "Invalid Date or Time",
                "Enter date as YYYY-MM-DD and time as HH:MM:SS."
            )
            return

        try:
            success, message = self.booking_controller.create_booking(
                customer_id,
                pickup,
                dropoff,
                booking_date,
                booking_time
            )

            if success:
                messagebox.showinfo("Success", message)
                self.customer_dashboard()
            else:
                messagebox.showerror("Booking Error", message)

        except Exception as e:
            messagebox.showerror("Booking Error", str(e))

    # VIEW CUSTOMER BOOKINGS
    def view_my_bookings(self):
        bookings = self.booking_controller.view_bookings(
            self.current_customer_id
        )

        if bookings is None:
            messagebox.showerror(
                "Error",
                "Unable to retrieve bookings."
            )
            self.customer_dashboard()
            return

        self.customer_view.show_my_bookings(bookings)

    # CANCEL SELECTED BOOKING
    def cancel_selected_booking(self):
        selected = self.booking_list.curselection()

        if not selected:
            messagebox.showerror(
                "Error",
                "Please select a booking first."
            )
            return

        booking_id = self.booking_ids[selected[0]]

        confirm = messagebox.askyesno(
            "Confirm Cancellation",
            "Are you sure you want to cancel this booking?"
        )

        if confirm:
            success, message = self.booking_controller.cancel_booking(
                booking_id,
                self.current_customer_id
            )

            if success:
                messagebox.showinfo("Success", message)
                self.view_my_bookings()
            else:
                messagebox.showerror("Error", message)


# RUN APPLICATION
if __name__ == "__main__":
    root = tk.Tk()
    app = TaxiBookingSystem(root)
    root.mainloop()
