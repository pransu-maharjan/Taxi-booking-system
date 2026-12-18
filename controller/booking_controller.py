from model.bookings import Booking


class BookingController:

    def __init__(self):
        self.booking = Booking()
# create a new booking
    def create_booking(self, customer_id, pickup, dropoff, booking_date, booking_time):
        return self.booking.create_booking(
            customer_id, pickup, dropoff, booking_date, booking_time
        )
    
# view bookings for a customer
    def view_bookings(self, customer_id):
        return self.booking.view_bookings(customer_id)
    
# cancel a booking
    def cancel_booking(self, booking_id, customer_id):
        return self.booking.cancel_booking(booking_id, customer_id)
    
# view assigned trips for a driver
    def view_assigned_trips(self, driver_id):
        return self.booking.view_assigned_trips(driver_id)
    
# view all bookings for admin
    def view_all_bookings(self):
        return self.booking.view_all_bookings()

# GET ALL DRIVERS
    def get_all_drivers(self):
        return self.booking.get_all_drivers()

 # ASSIGN DRIVER TO BOOKING
    def assign_driver(self, booking_id, driver_id):
        return self.booking.assign_driver(
            booking_id,
            driver_id
        )

# DRIVER ACCEPTS A RIDE
    def accept_ride(self, booking_id, driver_id):
        return self.booking.accept_ride(booking_id, driver_id)

# DRIVER COMPLETES A RIDE
    def complete_ride(self, booking_id, driver_id):
        return self.booking.complete_ride(booking_id, driver_id)
