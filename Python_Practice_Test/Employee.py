class Employee :
    def __init__(self) :
        self.__salary = 50000 
    
    def increment(self, salary) :
        self.__salary += salary
        return self.__salary

    def deduct(self, salary) :
        self.__salary -= salary
        return self.__salary

    def get__salary(self):
        return self.__salary 

E = Employee()

print("Increment salary 10000:" ,E.increment(10000))

print("Deduct salary 5000 :" ,E.deduct(5000))

print("Final salary :" ,E.get__salary()) 