from model.database import connect_db


class Driver:

    def get_driver_by_email(self, email):

        connection = connect_db()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT driver_id, name, password_hash, salt
                FROM drivers
                WHERE email = %s
                """,
                (email,)
            )

            return cursor.fetchone()

        except Exception as e:
            print("Driver login error:", e)
            return None

        finally:
            if cursor:
                cursor.close()

            connection.close()