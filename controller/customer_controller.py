import hashlib
import secrets
import hmac

from model.customer import Customer


class CustomerController:

    def __init__(self, app):
        self.app = app
        self.customer = Customer()

    def register(self, name, address, phone, email, password):

        salt = secrets.token_hex(16)

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            salt.encode(),
            200000
        ).hex()

        return self.customer.register(
            name,
            address,
            phone,
            email,
            password_hash,
            salt
        )

    def login(self, email, password):

        customer = self.customer.get_customer_by_email(email)

        if customer is None:
            return False, "Customer not found or database connection failed."

        customer_id, name, stored_hash, salt = customer

        entered_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            salt.encode(),
            200000
        ).hex()

        if hmac.compare_digest(entered_hash, stored_hash):
            return True, (customer_id, name)

        return False, "Incorrect password."

    def logout(self):
        self.app.current_customer_id = None
        self.app.current_customer_name = None
        self.app.create_home_page()