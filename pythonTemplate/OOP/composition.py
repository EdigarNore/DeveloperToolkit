
class Engine:

    def start(self):
        print("Engine started.")


class Car:

    def __init__(self, brand):
        self.brand = brand
        self.engine = Engine()

    def start_car(self):
        print(self.brand, "is starting.")
        self.engine.start()


car = Car("Toyota")

car.start_car()
