class UnderAgeError(Exception):
    pass    
class InvalidAgeError(Exception):
    pass    
class AgeVerification:
    def __init__(self, age):
        self.age = age

    def verify_age(self):
        if self.age < 18:
            raise UnderAgeError("You are underage. Access denied.")
        elif self.age > 120:
            raise InvalidAgeError("Invalid age. Please enter a valid age.")
        else:
            print("Age verified. Access granted.")
try:
    age = int(input("Enter your age: "))
    age_verification = AgeVerification(age)
    age_verification.verify_age()
except UnderAgeError as e:
    print(e)
except InvalidAgeError as e:
    print(e)
except ValueError:
    print("Invalid input. Please enter a valid age.")

    