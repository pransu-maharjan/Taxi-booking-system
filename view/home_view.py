
import tkinter as tk


class HomeView:

    def __init__(self, app):
        self.app = app

    def show(self):
        self.app.clear_page()

        tk.Label(
            self.app.main_frame,
            text="GO_RIDE",
            font=("Arial", 38, "bold"),
            fg="#F4C430",
            bg="white"
        ).pack(pady=(100, 5))

        tk.Label(
            self.app.main_frame,
            text="TAXI BOOKING SYSTEM",
            font=("Arial", 18, "bold"),
            fg="#193653",
            bg="white"
        ).pack(pady=10)

        tk.Label(
            self.app.main_frame,
            text="Your journey, our responsibility.",
            font=("Arial", 13),
            bg="white",
            fg="gray"
        ).pack(pady=15)

        button_frame = tk.Frame(
            self.app.main_frame,
            bg="white"
        )
        button_frame.pack(pady=40)

        buttons = [
            ("Customer Login", self.app.customer_login),
            ("Driver Login", self.app.driver_login),
            ("Admin Login", self.app.admin_login)
        ]

        for text, command in buttons:
            self.app.make_button(
                button_frame,
                text,
                command
            ).pack(pady=10)
