import mysql.connector
from mysql.connector import Error


def connect_db():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
             password="pransu@0612",
             database="taxi_booking_system"
        )

        if connection.is_connected():
            return connection

    except Error as e:
        print("Database connection error:", e)

    return None

if __name__ == "__main__":
    connection = connect_db()

    if connection:
        print("MySQL Connected Successfully!")
        connection.close()
    else:
        print("Connection Failed!")