class Elevator:
    def __init__(self, bottom_floor, top_floor):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.current_floor = bottom_floor

    def floor_up(self):
        if self.current_floor < self.top_floor:
            self.current_floor += 1
        print("Elevator is now on floor", self.current_floor)

    def floor_down(self):
        if self.current_floor > self.bottom_floor:
            self.current_floor -= 1
        print("Elevator is now on floor", self.current_floor)

    def go_to_floor(self, destination):
        if destination < self.bottom_floor or destination > self.top_floor:
            print("Invalid floor!")
            return

        while self.current_floor < destination:
            self.floor_up()

        while self.current_floor > destination:
            self.floor_down()

class Building:
    def __init__(self, bottom_floor, top_floor, number_of_elevators):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor

        self.elevators = []

        for i in range(number_of_elevators):
            elevator = Elevator(bottom_floor, top_floor)
            self.elevators.append(elevator)

    def run_elevator(self, elevator_number, destination_floor):
        if elevator_number < 1 or elevator_number > len(self.elevators):
            print("Invalid elevator number!")
            return

        elevator = self.elevators[elevator_number - 1]
        elevator.go_to_floor(destination_floor)

    def fire_alarm(self):
        print("\nFIRE ALARM! All elevators are returning to the bottom floor!")

        for i, elevator in enumerate(self.elevators):
            print("\nElevator", i + 1)
            elevator.go_to_floor(self.bottom_floor)

h = Elevator(1, 10)

destination = int(input("Choose your destination floor (1-10): "))

h.go_to_floor(destination)

print("\nReturning to the bottom floor...")
h.go_to_floor(1)

building = Building(1, 10, 3)

while True:
    print("1. Run an elevator")
    print("2. Fire alarm")
    print("0. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        elevator_number = int(input("Choose elevator (1-3): "))
        destination_floor = int(input("Choose destination floor (1-10): "))

        building.run_elevator(elevator_number, destination_floor)

    elif choice == "2":
        building.fire_alarm()

    elif choice == "0":
        print("Program ended.")
        break

    else:
        print("Invalid choice!")