# We create a Vehicle class which is the parent of Car and the grandparent of ElectricCar
class Vehicle:
    # The __init__ function is essential to initialize class attributes
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        print("Vehicle created")
    
    def display_info(self):
        print(f"Details: {self.make}, {self.model}, {self.year}")
        
    def start_engine(self):
        print("Engine Started")

# Car class inherits from Vehicle
class Car(Vehicle):
    # We add Car’s own parameter num_doors
    def __init__(self, make, model, year, num_doors):
        super().__init__(make, model, year)
        self.num_doors = num_doors
    
    # Override display_info
    def display_info(self):
        super().display_info()
        print(f"Number of doors: {self.num_doors}")
    
    def honk(self):
        print("Beep beep")

# ElectricCar inherits from Car (and Vehicle indirectly)
class ElectricCar(Car):
    # We add battery_range specific to ElectricCar
    def __init__(self, make, model, year, num_doors, battery_range):
        super().__init__(make, model, year, num_doors)
        self.battery_range = battery_range
        print("Electric Car created")

    # Override display_info properly
    def display_info(self):
        super().display_info()
        print(f"Battery Range: {self.battery_range} km")

    def charge(self):
        print("CHARGING...")

# Testing the classes
my_vehicle = Vehicle("Generic", "Transport", 2020)
my_car = Car("Toyota", "RAV4", 2026, 4)
my_electric_car = ElectricCar("Tesla", "Model 3", 2026, 4, 350)

print("*" * 50)
my_vehicle.display_info()
my_car.display_info()
my_electric_car.display_info()
print("*" * 50)
my_vehicle.start_engine()
my_car.start_engine()
my_electric_car.start_engine()
print("*" * 50)
my_car.honk()
my_electric_car.honk()
print("*" * 50)
my_electric_car.charge()
