class Car:
    def __init__(self, brand, wheels=5):
        self.brand = brand
        self.wheels = wheels

    def drive(self):
        return f"{self.brand} едет по дороге"


class Boat:
    def __init__(self, brand, propellers=1):
        self.brand = brand
        self.propellers = propellers

    def sail(self):
        return f"{self.brand} плывёт по воде"


class AmphibiousVehicle(Car, Boat):
    def __init__(self, brand, wheels=5, propellers=1):
        Car.__init__(self, brand, wheels)
        Boat.__init__(self, brand, propellers)

    def move(self):
        return f"{Car.drive(self)} и {Boat.sail(self)}"


amphibious_vehicle = AmphibiousVehicle("Amphibious V")

print(amphibious_vehicle.move())
