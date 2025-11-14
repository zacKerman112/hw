
class Cars:
    def __init__(self, bmw_m1, mazda_6, opel_astra):
        self.bmw_m1 = bmw_m1
        self.mazda_6 = mazda_6
        self.opel_astra = opel_astra

class Car_book_system:
    def __init__(self, cars):
        self.cars = cars

    def view_car_list(self):
        car_list = [
            f"BMW M1: {self.cars.bmw_m1}",
            f"Mazda 6: {self.cars.mazda_6}",
            f"Opel Astra: {self.cars.opel_astra}"
        ]
        for car in car_list:
            print(car)
            
    def choose_car():
        pass

    def reserve_car():
        pass
    def rental_confirmation():
        pass