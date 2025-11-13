class Car:
    def __init__(self, marka, model):
        self.marka = marka
        self.model = model
        self.__speed = 0  

    def accelerate(self):
        """Tezlikni oshirish."""
        self.__speed += 10
        if self.__speed > 200:
            self.__speed = 200  

    def brake(self):
        """Tezlikni kamaytirish."""
        self.__speed -= 10
        if self.__speed < 0:
            self.__speed = 0  

    def get_speed(self):
        """Tezlikni faqat CarControlSystem klassi orqali ko'rish mumkin."""
        if isinstance(self, CarControlSystem):
            return "xavfli" if self.__speed >= 200 else self.__speed
        else:
            raise PermissionError("Tezlik ma'lumotiga kirish ruxsat etilmagan.")

    def __str__(self):
        return f"{self.marka} {self.model} - Tezlik: {self.__speed} km/h"


class CarControlSystem(Car):
    pass  

car = Car("Toyota", "Camry")
control_system = CarControlSystem("BMW", "X5")


car.accelerate()
car.accelerate()
print(car)  


try:
    print(car.get_speed())
except PermissionError as e:
    print(e)  


print(control_system.get_speed())  


for _ in range(20):
    control_system.accelerate()

print(control_system.get_speed())  
print(control_system)

control_system.brake()
print(control_system.get_speed())  


