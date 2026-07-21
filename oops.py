'''
class A:
    def __init__(self,name, age, gender):
        self.__name = name #Private variable can be accessed inside of same class which defines with __
        self._age = age # Protected variable can be accessed inside of same class with _
        self.gender = gender # Public variable can be accessed inside and outside of all classes with no prefix
    def display(self):
        print(self.__name)
        print(self._age)
        print(self.gender)
    
    def setAge(self,age):
        self._age = age
    def getAge(self):
        return self._age

a1 = A("sriram", 21, "male")
a2 = A("divya", 21, "female")
#print(a1, __name)
#print(a2, _age)
#print(a2.gender)
print(a1.display())
a1.setAge(22)
print(a1.display()) '''

#Abstraction
from abc import ABC, abstractmethod
class BankAccount(ABC):
    def __init__(self,balance):
        self.__balance = amount
    def deposit(self,amount):
        self.__balance += amount
    def withdraw(self,amount):
        self.__balance -= amount

    def getBalance(self):
        return self.__balance
    @abstractmethod
    def interestcalc(self):
        pass
class SavingsAccount(BankAccount):
    def interestcalc(self):
        return self.__balance * 0.05
    
#Polymorphism
class Animal:
    print("Animal Sound")
class Dog(Animal):
    def sound(self):
        print("Woof")
class Cat(Animal):
    def sound(self):
        print("Meow")