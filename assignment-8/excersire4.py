import random
class Car:
    def __init__(self, name, max_speed):
        self.name = name
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0
    def accelerate(self, change):
        self.current_speed += change

        if self.current_speed < 0:
            self.current_speed = 0

        if self.current_speed > self.max_speed:
            self.current_speed = self.max_speed
    def drive(self):
        self.travelled_distance += self.current_speed
class Race:
    def __init__(self, name, distance, cars):
        self.name = name
        self.distance = distance
        self.cars = cars
    def hour_passes(self):
        for car in self.cars:
            change = random.randint(-10, 15)
            car.accelerate(change)
            car.drive()
    def print_status(self):
        print("\n" + "=" * 65)
        print(self.name)
        print("=" * 65)
        print(f"{'Car':<12}{'Max Speed':>12}{'Current Speed':>18}{'Distance':>15}")
        print("-" * 65)
        for car in self.cars:
            print(
                f"{car.name:<12}"
                f"{car.max_speed:>12}"
                f"{car.current_speed:>18}"
                f"{car.travelled_distance:>15}"
            )
        print("=" * 65)
    def race_finished(self):
        for car in self.cars:
            if car.travelled_distance >= self.distance:
                return True
        return False
cars = []
for i in range(10):
    max_speed = random.randint(100, 200)
    car = Car("Car " + str(i + 1), max_speed)
    cars.append(car)
race = Race("Grand Demolition Derby", 8000, cars)
print("Welcome to", race.name)
print("Race distance:", race.distance, "km")
hours = 0
while not race.race_finished():
    race.hour_passes()
    hours += 1
    if hours % 10 == 0:
        print("\nStatus after", hours, "hours:")
        race.print_status()
print("Total hours:", hours)
race.print_status()