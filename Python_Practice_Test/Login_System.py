class AccountLock(Exception):
    pass 

class LoginSystem:

    def __init__(self, Password ):
        self.__password = Password
        self.attempts = 3

    def login(self, password):
        if self.attempts == 0 :
            raise AccountLock("Account has been locked due to too many failed login attempts.")
        
        if password == self.__password:
            print("Login successful!")
        else :
            self.attempts -= 1 
            print("Wrong Password , remaining attempts :",self.attempts)  
login= LoginSystem(Password = "Python@1234")
try :
    while True :
        Password = input("Enter your password :")
        login.login(Password)
except AccountLock as e:   
    print(e)
        
    

