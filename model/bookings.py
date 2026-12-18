
from model.database import connect_db


class Booking:

    # CREATE A NEW BOOKING
    def create_booking(self, customer_id, pickup, dropoff,
                       booking_date, booking_time):

        connection = connect_db()

        if connection is None:
            return False, "Database connection failed."

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO bookings
                (customer_id, pickup, dropoff, booking_date,
                 booking_time, status)
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            values = (
                customer_id, pickup, dropoff,
                booking_date, booking_time, "Pending"
            )

            cursor.execute(query, values)
            connection.commit()

            return True, "Booking created successfully!"

        except Exception as e:
            connection.rollback()
            return False, str(e)

        finally:
            if cursor:
                cursor.close()
            connection.close()

    # VIEW BOOKINGS FOR A CUSTOMER
    def view_bookings(self, customer_id):

        connection = connect_db()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                SELECT b.booking_id, b.pickup, b.dropoff,
                       b.booking_date, b.booking_time,
                       b.status, d.name
                FROM bookings AS b
                LEFT JOIN drivers AS d
                ON b.driver_id = d.driver_id
                WHERE b.customer_id = %s
                ORDER BY b.booking_id DESC
            """

            cursor.execute(query, (customer_id,))
            return cursor.fetchall()

        except Exception as e:
            print("Error viewing bookings:", e)
            return None

        finally:
            if cursor:
                cursor.close()
            connection.close()

    # CANCEL A BOOKING FOR A CUSTOMER
    def cancel_booking(self, booking_id, customer_id):

        connection = connect_db()

        if connection is None:
            return False, "Database connection failed."

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                UPDATE bookings
                SET status = %s
                WHERE booking_id = %s
                AND customer_id = %s
                AND status = 'Pending'
            """

            cursor.execute(
                query,
                ("Cancelled", booking_id, customer_id)
            )

            connection.commit()

            if cursor.rowcount == 0:
                return False, "Booking not found or cannot be cancelled."

            return True, "Booking cancelled successfully!"

        except Exception as e:
            connection.rollback()
            return False, str(e)

        finally:
            if cursor:
                cursor.close()
            connection.close()

    # VIEW ASSIGNED TRIPS FOR DRIVER
    def view_assigned_trips(self, driver_id):

        connection = connect_db()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                SELECT b.booking_id, c.name, b.pickup, b.dropoff,
                       b.booking_date, b.booking_time, b.status
                FROM bookings AS b
                JOIN customers AS c
                ON b.customer_id = c.customer_id
                WHERE b.driver_id = %s
                ORDER BY b.booking_date, b.booking_time
            """

            cursor.execute(query, (driver_id,))
            return cursor.fetchall()

        except Exception as e:
            print("Error viewing assigned trips:", e)
            return None

        finally:
            if cursor:
                cursor.close()
            connection.close()

    # VIEW ALL BOOKINGS FOR ADMIN
    def view_all_bookings(self):

        connection = connect_db()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                SELECT b.booking_id, b.customer_id, b.pickup,
                       b.dropoff, b.booking_date, b.booking_time,
                       b.status, d.name
                FROM bookings AS b
                LEFT JOIN drivers AS d
                ON b.driver_id = d.driver_id
                ORDER BY b.booking_date, b.booking_time
            """

            cursor.execute(query)
            return cursor.fetchall()

        except Exception as e:
            print("Error viewing all bookings:", e)
            return None

        finally:
            if cursor:
                cursor.close()
            connection.close()

    # GET ALL DRIVERS
    def get_all_drivers(self):

        connection = connect_db()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT driver_id, name, phone FROM drivers ORDER BY name"
            )

            return cursor.fetchall()

        except Exception as e:
            print("Error retrieving drivers:", e)
            return None

        finally:
            if cursor:
                cursor.close()
            connection.close()

    # ASSIGN DRIVER TO BOOKING WITH SCHEDULE CHECK
    def assign_driver(self, booking_id, driver_id):

        connection = connect_db()

        if connection is None:
            return False, "Database connection failed."

        cursor = None

        TRIP_DURATION_MINUTES = 60

        try:
            cursor = connection.cursor()

            # 1. Lock the selected driver
            # This also helps prevent simultaneous assignments
            cursor.execute("""
                SELECT driver_id
                FROM drivers
                WHERE driver_id = %s
                FOR UPDATE
            """, (driver_id,))

            driver = cursor.fetchone()

            if driver is None:
                connection.rollback()
                return False, "Driver not found."

            # 2. Check that booking exists and is unassigned
            cursor.execute("""
                SELECT booking_id, booking_date, booking_time,
                       status, driver_id
                FROM bookings
                WHERE booking_id = %s
                FOR UPDATE
            """, (booking_id,))

            booking = cursor.fetchone()

            if booking is None:
                connection.rollback()
                return False, "Booking not found."

            if booking[3] != "Pending" or booking[4] is not None:
                connection.rollback()
                return False, (
                    "This booking is already assigned "
                    "or is not pending."
                )

            booking_date = booking[1]
            booking_time = booking[2]

            # 3. Check for overlapping rides for the same driver
            cursor.execute("""
                SELECT booking_id
                FROM bookings
                WHERE driver_id = %s
                AND status IN ('Assigned', 'Accepted')

                AND TIMESTAMP(booking_date, booking_time)
                    < DATE_ADD(
                        TIMESTAMP(%s, %s),
                        INTERVAL %s MINUTE
                    )

                AND DATE_ADD(
                    TIMESTAMP(booking_date, booking_time),
                    INTERVAL %s MINUTE
                ) > TIMESTAMP(%s, %s)

                LIMIT 1
            """, (
                driver_id,
                booking_date,
                booking_time,
                TRIP_DURATION_MINUTES,
                TRIP_DURATION_MINUTES,
                booking_date,
                booking_time
            ))

            overlapping_booking = cursor.fetchone()

            if overlapping_booking is not None:
                connection.rollback()
                return False, (
                    "Driver is already busy at this time. "
                    "Please select another driver or time."
                )

            # 4. Assign driver only if all checks pass
            cursor.execute("""
                UPDATE bookings
                SET driver_id = %s,
                    status = 'Assigned'
                WHERE booking_id = %s
                AND status = 'Pending'
                AND driver_id IS NULL
            """, (driver_id, booking_id))

            if cursor.rowcount == 0:
                connection.rollback()
                return False, "Booking could not be assigned."

            connection.commit()

            return True, "Driver assigned successfully!"

        except Exception as e:
            connection.rollback()
            return False, str(e)

        finally:
            if cursor:
                cursor.close()

            connection.close()


    # DRIVER ACCEPTS A RIDE
    def accept_ride(self, booking_id, driver_id):

        connection = connect_db()

        if connection is None:
            return False, "Database connection failed."

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                UPDATE bookings
                SET status = 'Accepted'
                WHERE booking_id = %s
                AND driver_id = %s
                AND status = 'Assigned'
            """

            cursor.execute(query, (booking_id, driver_id))
            connection.commit()

            if cursor.rowcount == 0:
                return False, "Ride cannot be accepted."

            return True, "Ride accepted successfully!"

        except Exception as e:
            connection.rollback()
            return False, str(e)

        finally:
            if cursor:
                cursor.close()
            connection.close()

    # DRIVER COMPLETES A RIDE
    def complete_ride(self, booking_id, driver_id):

        connection = connect_db()

        if connection is None:
            return False, "Database connection failed."

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                UPDATE bookings
                SET status = 'Completed'
                WHERE booking_id = %s
                AND driver_id = %s
                AND status = 'Accepted'
            """

            cursor.execute(query, (booking_id, driver_id))
            connection.commit()

            if cursor.rowcount == 0:
                return False, "Ride cannot be completed."

            return True, "Ride completed successfully!"

        except Exception as e:
            connection.rollback()
            return False, str(e)

        finally:
            if cursor:
                cursor.close()
            connection.close()
