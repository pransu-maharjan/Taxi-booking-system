import hashlib
import secrets
from getpass import getpass

from model.database import connect_db


name = input("Enter driver name: ")
phone = input("Enter phone number: ")
email = input("Enter driver email: ")
password = getpass("Enter driver password: ")

salt = secrets.token_hex(16)

password_hash = hashlib.pbkdf2_hmac(
    "sha256",
    password.encode(),
    salt.encode(),
    200000
).hex()

connection = connect_db()
cursor = connection.cursor()

query = """
    INSERT INTO drivers
    (name, phone, email, password_hash, salt)
    VALUES (%s, %s, %s, %s, %s)
"""

cursor.execute(query, (name, phone, email, password_hash, salt))
connection.commit()

print("Driver account created successfully!")

cursor.close()
connection.close()