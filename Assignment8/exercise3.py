class Elevator:
    def __init__(self, bottom, top):
        self.bottom = bottom
        self.top = top
        self.current_floor = bottom

    def floor_up(self):
        if self.current_floor < self.top:
            self.current_floor +=1
            print("Elevator is now at floor", self.current_floor)

    def floor_down(self):
        if self.current_floor > self.bottom:
            self.current_floor -=1
            print("Elevator is now at floor", self.current_floor)

    def go_to_floor(self, floor):
        if floor > self.current_floor:
            while self.current_floor < floor:
                self.floor_up()

        elif floor < self.current_floor:
            while self.current_floor > floor:
                self.floor_down()


class Building:
    def __init__(self, bottom, top, number_of_elevators):
        self.bottom = bottom
        self.top = top
        self.elevators = []

        for i in range(number_of_elevators):
            elevator = Elevator(bottom, top)
            self.elevators.append(elevator)

    def run_elevator(self, elevator_number, destination_floor):
        elevator = self.elevators[elevator_number]
        elevator.go_to_floor(destination_floor)

    def fire_alarm(self):
        for elevator in self.elevators:
            elevator.go_to_floor(self.bottom)


building = Building(1, 10, 3)

print("Elevator 1:")
building.run_elevator(0, 6)
print("Elevator 2:")
building.run_elevator(1, 8)
print("Elevator 3:")
building.run_elevator(2, 3)
print("Fire Alarm!!")
building.fire_alarm()