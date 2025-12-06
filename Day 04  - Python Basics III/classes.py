class Vehicle:
    def __init__(self,type, make, model):
        self.type = type
        self.make = make
        self.model = model

    def moves(self):
        print(f"Vehicle -> {self.make} is moving along......")

    def get_make_model(self):
        return f"Vehicle Details: \n\t Type: {self.type} \n\t Make: {self.make} \n\t model: {self.model}"

my_car = Vehicle("Car", "BMW", "M5")
my_car.moves()
print(f"My car is a {my_car.get_make_model()}")

print(' ')

your_car = Vehicle("Car", "Audi", "A8")
your_car.moves()
print(f"Your car is a {your_car.get_make_model()}")

print('\n\n')


# Inheritance
class Airplane(Vehicle):
    def moves(self):
        print(f"Airplane -> {self.make} Flies along......")

class Truck(Vehicle):
    def moves(self):
        print(f"Truck -> {self.make} Rumbles along......")

class GolfCart(Vehicle):
    pass

boing = Airplane("Airplane", "Boeing", "747")
boing.moves()
print(f"{boing.get_make_model()}")

print(' ')

mack = Truck("Truck", "Mack", "Anthem")
mack.moves()
print(f"{mack.get_make_model()}")

print(' ')

golfWagon = GolfCart("Golf Cart", "Yamaha", "GC100")
golfWagon.moves()
print(f"{golfWagon.get_make_model()}")
