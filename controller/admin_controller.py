
import hashlib
import hmac

from model.admin import Admin


class AdminController:

    def __init__(self, app):
        self.app = app
        self.admin = Admin()

    def login(self, email, password):
        admin = self.admin.get_admin_by_email(email)
        if admin is None:
            return False

        _, stored_hash, salt = admin
        entered_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            salt.encode(),
            200000,
        ).hex()
        return hmac.compare_digest(entered_hash, stored_hash)
