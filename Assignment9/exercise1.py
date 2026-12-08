class Ride:

    def __init__(self, driver_name, distance_km):
        self.driver_name = driver_name
        self.distance_km = distance_km

    def calculate_fare(self):
        return 0

    def ride_type(self):
        return "Ride"

    def print_receipt(self):
        fare = self.calculate_fare()
        print(self.ride_type(), f"Driver {self.driver_name} |", f"{self.distance_km} km |", f"Fare {fare:,.0f} VND")

class BikeRide(Ride):

    def __init__(self, driver_name, distance_km,):
        super().__init__(driver_name, distance_km)

    def calculate_fare(self):
        return 12000 + 4500*self.distance_km

    def ride_type(self):
        return "Bike"

class CarRide(Ride):

    def __init__(self, driver_name, distance_km, seats):
        super().__init__(driver_name, distance_km)
        self.seat = seats

    def calculate_fare(self):
        if self.seat == 4:
            return 25000 + 10000*self.distance_km
        elif self.seat == 7:
            return 30000 + 13000*self.distance_km

    def ride_type(self):
        if self.seat == 4:
            return "Car 4-seat"
        elif self.seat == 7:
            return "Car 7-seat"

class PremiumCarRide(CarRide):

    def calculate_fare(self):
        return CarRide.calculate_fare(self)*1.20

    def ride_type(self):
        if self.seat == 4:
            return "Premium 4-seat"
        elif self.seat == 7:
            return "Premium 7-seat"

bike = BikeRide("Hoàng", 10)
bike.print_receipt()
car4 = CarRide("Quân", 25, 4)
car4.print_receipt()
premiumcar7 = PremiumCarRide("Minh", 30, 7)
premiumcar7.print_receipt()