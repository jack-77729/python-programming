class Bike:
    def __init__(self,no_of_wheels,no_of_airbags,no_of_seats):
        self.no_of_wheels=no_of_wheels
        self.no_of_airbags=no_of_airbags
        self.no_of_seats=no_of_seats
    def mileage(self):
        print("better")
    def speed(self):
        print("high")
bmw=bike(4,5,6)
print(bmw.no_of_wheels,bmw.no_of)