from model.database import connect_db


class Customer:

    def register(self, name, address, phone, email, password_hash, salt):

        connection = connect_db()

        if connection is None:
            return False, "Database connection failed."

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO customers
                (name, address, phone, email, password_hash, salt)
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            values = (
                name,
                address,
                phone,
                email,
                password_hash,
                salt
            )

            cursor.execute(query, values)
            connection.commit()

            return True, "Customer registered successfully!"

        except Exception as e:
            connection.rollback()
            return False, str(e)

        finally:
            if cursor:
                cursor.close()

            connection.close()

    def get_customer_by_email(self, email):

        connection = connect_db()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT customer_id, name, password_hash, salt
                FROM customers
                WHERE email = %s
                """,
                (email,)
            )

            return cursor.fetchone()

        except Exception as e:
            print("Customer login error:", e)
            return None

        finally:
            if cursor:
                cursor.close()

            connection.close()