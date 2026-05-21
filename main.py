class Person:
    def __init__(self,firstname,lastname):
        self.firstname = firstname
        self.lastname = lastname
    def printname(self):      
       print(self.firstname,self.lastname)
class Student(Person):
    def __init__(self,firstname,lastname,year):
        super().__init__(firstname,lastname)
        self.graduationyear = year
    def welcome(self):
        print("Welcome",self.firstname,self.lastname,"to the class of",self.graduationyear)
x = Student("John","Doe",2022)
x.welcome()


