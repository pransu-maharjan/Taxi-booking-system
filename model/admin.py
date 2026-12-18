from model.database import connect_db


class Admin:

    def get_admin_by_email(self, email):
        connection = connect_db()

        if connection is None:
            return None

        cursor = None
        try:
            cursor = connection.cursor()
            cursor.execute(
                """
                SELECT admin_id, password_hash, salt
                FROM admins
                WHERE email = %s
                """,
                (email,),
            )
            return cursor.fetchone()
        except Exception as e:
            print("Admin login error:", e)
            return None
        finally:
            if cursor:
                cursor.close()
            connection.close()
