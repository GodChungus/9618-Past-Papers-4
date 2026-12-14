class Vehicle:
    def __init__(self, ID, MaxSpeed, IncreaseAmount):
        self.__CurrentSpeed = 0  # This is an integer.
        self.__HorizontalPosition = 0  # This is an integer.
        self.__ID = ID  # This is a string.
        self.__MaxSpeed = MaxSpeed  # This is an integer.
        self.__IncreaseAmount = IncreaseAmount  # This is an integer.

    def GetCurrentSpeed(self):
        return self.__CurrentSpeed

    def GetIncreaseAmount(self):
        return self.__IncreaseAmount

    def GetMaxSpeed(self):
        return self.__MaxSpeed

    def GetHorizontalPosition(self):
        return self.__HorizontalPosition

    def SetCurrentSpeed(self, NewSpeed):
        self.__CurrentSpeed = NewSpeed

    def SetHorizontalPosition(self, NewPosition):
        self.__HorizontalPosition = NewPosition

    def IncreaseSpeed(self):
        self.__CurrentSpeed += self.__IncreaseAmount
        if self.__CurrentSpeed > self.__MaxSpeed:
            self.__CurrentSpeed = self.__MaxSpeed
        self.__HorizontalPosition += self.__CurrentSpeed


class Helicopter(Vehicle):
    def __init__(self, ID, MaxSpeed, IncreaseAmount, VerticalChange, MaxHeight):
        super().__init__(ID, MaxSpeed, IncreaseAmount)
        self.__VerticalChange = VerticalChange  # This is an integer.
        self.__MaxHeight = MaxHeight  # This is an integer.
        self.__VerticalPosition = 0  # This is an integer.
        self.__CurrentSpeed = 0  # This is an integer.

    def IncreaseSpeed(self):
        self.__VerticalPosition += self.__VerticalChange
        if self.__VerticalPosition > self.__MaxHeight:
            self.__VerticalPosition = self.__MaxHeight
        self.__CurrentSpeed += self.__IncreaseAmount
        if self.__CurrentSpeed > self.__MaxSpeed:
            self.__CurrentSpeed = self.__MaxSpeed
        self.__HorizontalPosition += self.__CurrentSpeed

    def GetVerticalPosition(self):
        return self.__VerticalPosition


def output_info(input_vehicle):
    if isinstance(input_vehicle, Helicopter):
        print(f'The vehicle is going at {input_vehicle.GetCurrentSpeed()} speed. It has a horizontal position '
              f'of {input_vehicle.GetHorizontalPosition()}. It has a vertical position of '
              f'{input_vehicle.GetVerticalPosition()}.')
    else:
        print(f'The vehicle is going at {input_vehicle.GetCurrentSpeed()} speed. It has a horizontal position '
              f'of {input_vehicle.GetHorizontalPosition()}.')


vehicle_1 = Vehicle("Tiger", 100, 20)
vehicle_2 = Helicopter("Lion", 350, 40, 3, 100)
vehicle_1.IncreaseSpeed()
vehicle_1.IncreaseSpeed()
output_info(vehicle_1)
vehicle_2.IncreaseSpeed()
vehicle_2.IncreaseSpeed()
output_info(vehicle_2)
