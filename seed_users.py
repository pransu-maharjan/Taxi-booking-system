import hashlib
import secrets

from model.database import connect_db


DEMO_CUSTOMER = {
    "name": "Demo Customer",
    "address": "123 Demo Street",
    "phone": "5550101",
    "email": "customer@example.com",
    "password": "Customer123!",
}

DEMO_DRIVERS = [
    {
        "name": "Demo Driver 1",
        "phone": "5550102",
        "email": "driver@example.com",
        "password": "Driver123!",
    },
    {
        "name": "Demo Driver 2",
        "phone": "5550103",
        "email": "driver2@example.com",
        "password": "Driver123!",
    },
    {
        "name": "Demo Driver 3",
        "phone": "5550104",
        "email": "driver3@example.com",
        "password": "Driver123!",
    },
]

DEMO_ADMIN = {
    "name": "System Administrator",
    "email": "admin@gmail.com",
    "password": "admin123",
}


def hash_password(password):
    salt = secrets.token_hex(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        200000,
    ).hex()
    return password_hash, salt


def seed_account(cursor, table, columns, account):
    cursor.execute(
        "SELECT 1 FROM {} WHERE email = %s".format(table),
        (account["email"],),
    )
    if cursor.fetchone():
        print("{} already exists; skipping.".format(account["email"]))
        return

    password_hash, salt = hash_password(account["password"])
    column_names = ", ".join(columns + ("password_hash", "salt"))
    placeholders = ", ".join(["%s"] * len(columns + ("password_hash", "salt")))
    values = tuple(account[column] for column in columns) + (password_hash, salt)

    cursor.execute(
        "INSERT INTO {} ({}) VALUES ({})".format(
            table,
            column_names,
            placeholders,
        ),
        values,
    )
    print("Created {}.".format(account["email"]))


def main():
    connection = connect_db()
    if connection is None:
        raise RuntimeError("Could not connect to MySQL; check model/database.py.")

    cursor = None
    try:
        cursor = connection.cursor()
        seed_account(
            cursor,
            "customers",
            ("name", "address", "phone", "email"),
            DEMO_CUSTOMER,
        )
        for driver in DEMO_DRIVERS:
            seed_account(
                cursor,
                "drivers",
                ("name", "phone", "email"),
                driver,
            )
        seed_account(
            cursor,
            "admins",
            ("name", "email"),
            DEMO_ADMIN,
        )
        connection.commit()
        print("Demo user seeding complete.")
    except Exception:
        connection.rollback()
        raise
    finally:
        if cursor:
            cursor.close()
        connection.close()


if __name__ == "__main__":
    main()
