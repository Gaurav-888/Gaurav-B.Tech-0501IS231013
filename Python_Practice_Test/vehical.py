from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass
    @abstractmethod
    def fuel_type(self):
        pass

class Car(Vehicle):
    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")

    def fuel_type(self):
        print("Car Fuel type :Petrol")


class Bike(Vehicle):
    def start(self):
        print("Bike started")

    def stop(self):
        print("Bike stopped")

    def fuel_type(self):
        print("Bike Fuel type :Petrol")


class Tesla(Vehicle):
    def start(self):
        print("Tesla started")

    def stop(self):
        print("Tesla stopped")

    def fuel_type(self):
        print("Tesla Electric")

v= Car()

v.start()
v.stop()
v.fuel_type()

b = Bike()
b.start()
b.stop()    
b.fuel_type()

t = Tesla()
t.start()
t.stop()
t.fuel_type()


