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
        print(
            f"[{self.ride_type()}] Driver: {self.driver_name} | "
            f"{self.distance_km} km | Fare: {fare:,.0f} VND"
        )


class BikeRide(Ride):
    def __init__(self, driver_name, distance_km):
        super().__init__(driver_name, distance_km)

    def calculate_fare(self):
        return 12000 + 4500 * self.distance_km

    def ride_type(self):
        return "Bike"


class CarRide(Ride):
    def __init__(self, driver_name, distance_km, seats):
        super().__init__(driver_name, distance_km)
        if seats not in (4, 7):
            raise ValueError("Seats must be 4 or 7.")
        self.seats = seats

    def calculate_fare(self):
        if self.seats == 4:
            return 25000 + 10000 * self.distance_km
        return 30000 + 13000 * self.distance_km

    def ride_type(self):
        return f"Car {self.seats}-seat"


class PremiumCarRide(CarRide):
    def calculate_fare(self):
        return CarRide.calculate_fare(self) * 1.2

    def ride_type(self):
        return f"Premium {self.seats}-seat"

if __name__ == "__main__":
    r1 = BikeRide("Minh", 5)
    r2 = CarRide("Lan", 10, 4)
    r3 = CarRide("Huy", 10, 7)
    r4 = PremiumCarRide("An", 10, 4)
    r5 = PremiumCarRide("Binh", 10, 7)

    for r in (r1, r2, r3, r4, r5):
        r.print_receipt()
