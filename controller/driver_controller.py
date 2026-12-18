import hashlib
import hmac

from model.driver import Driver


class DriverController:

    def __init__(self, app):
        self.app = app
        self.driver = Driver()

    def login(self, email, password):

        driver = self.driver.get_driver_by_email(email)

        if driver is None:
            return False, "Driver not found or database connection failed."

        driver_id, name, stored_hash, salt = driver

        entered_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            salt.encode(),
            200000
        ).hex()

        if hmac.compare_digest(entered_hash, stored_hash):
            return True, (driver_id, name)

        return False, "Incorrect password."

    def logout(self):
        self.app.current_driver_id = None
        self.app.current_driver_name = None
        self.app.create_home_page()