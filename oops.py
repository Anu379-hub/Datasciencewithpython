#Create a class called Student.
# class Student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def display(self):
#         print("Student Name :", self.name)
#         print("Student Age :", self.age)
# s1 = Student("Anu",19)
# s1.display()
#Question: Create a Student class that stores three details:
# class Student:
#     def __init__(self,name,age,marks):
#         self.name = name
#         self.age = age
#         self.marks = marks
#     def display(self):
#         print("Student:",self.name)
#         print("Age:",self.age)
#         print("Marks",self.marks)
        
# s1 = Student("Anu",19,90)
# s2 = Student("Ravi",20,85)
# s3 = Student("Priya",19,95)

# s1.display()
# s2.display()
# s3.display()
# Modifying Object Attributes
# class Car:
#     def __init__(self,brand,color):
#         self.brand = brand
#         self.color = color
#     def display(self):
#         print("Brand :",self.brand)
#         print("Color :", self.color)
# s1 = Car("BMW","Black")
# s1.display()
# s1.color = "White"
# s1.display()
#Problem 4 – Add Two Numbers Using a Class
# class Calculator:
#     def __init__(self,num1,num2):
#         self.num1 = num1
#         self.num2 = num2
#     def add(self):
#         return self.num1+self.num2
#     def sub(self):
#         return self.num1-self.num2
#     def mul(self):
#        return self.num1*self.num2
#     def div(self):
#        return self.num1/self.num2
# c1 = Calculator(20,10)
# print("Addition:",c1.add())
# print("substraction",c1.sub())
# print("multiplication",c1.mul())
# print("Division",c1.div())
#Problem 5 – Employee Salary Management
# class Employee:
#     def __init__(self,name,id,salary):
#         self.name = name
#         self.id   = id
#         self.salary = salary
#     def display(self):
#         print(f"Employee name :{self.name} \nEmployee ID :{self.id} \nsalary:{self.salary}")
#     def increase_salary(self,amount):
#         self.salary = self.salary + amount  
#         return self.salary
# c1 = Employee("Anusha",101,25000)
# c1.display()
# new_salary = c1.increase_salary(5000)
# print("Updated salary",new_salary)
# Problem 6 – Bank Account Management
# class BankAccount:
#     def __init__(self, name, balance):
#         self.name = name
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount
#         return self.balance

#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             return self.balance
#         else:
#             return "Insufficient balance!"

#     def check_balance(self):
#         return self.balance


# c = BankAccount("Anusha", 5000)

# print("Account Holder:", c.name)
# print("Initial Balance:", c.balance)

# c.deposit(2000)
# print("After Deposit:", c.check_balance())

# result = c.withdraw(1000)
# print("Withdrawal Result:", result)
# print("Current Balance:", c.check_balance())

#Problem 7 – Class Attributes vs Instance Attributes
# class Student:
#     #college is class attribute
#     college = "ABC"
#     def __init__(self,name, marks):
#         self.name = name
#         self.marks = marks
#     def display(self):
#         print("Student:", self.name)
#         print("Marks:", self.marks)
# c = Student("Anush",90)
# b = Student("ravi",85)
# #Because both objects can access the same class attribute.
# c.display()
# print(c.college)
# b.display()
# print(b.college)
# Student.college = "XYZ college"
# print(c.college)
# print(b.college)

#Problem 8 – Class Methods (@classmethod)
# Create a Company Management System.
# class Employee:
#     company = "ABC"
#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary
#     def display(self):
#         print("employee:", self.name)
#         print("salary:", self.salary)
#     @classmethod
#     def change_company(cls,newname):
#         cls.company = newname
# c = Employee("Anusha",25000)
# d = Employee("Ravi", 30000)
# class Employee:
#     company = "ABC"

#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def display(self):
#         print("Employee:", self.name)
#         print("Salary:", self.salary)
#         print("Company:", self.company)

#     @classmethod
#     def change_company(cls, newname):
#         cls.company = newname


# c = Employee("Anusha", 25000)
# d = Employee("Ravi", 30000)

# c.display()
# d.display()

# print("\nAfter changing company:\n")

# Employee.change_company("XYZ Company")

# c.display()
# d.display()
#Your challenge: Voting Eligibility
# A static method is a method that belongs logically to a class but doesn't need access to instance data (self) or class data (cls).
# class Voting:
#     @staticmethod
#     def check_age(age):
#         if age >= 18 :
#             return "Eligible"
#         else:
#             return "Not Eligible"
# print(Voting.check_age(6))
#Problem 10 – Encapsulation - Keeping data and methods together inside a class.
# - Controlling how that data is accessed or modified.
# class BankAccount:
#     def __init__(self,balance):
#         self.__balance = balance
#     def deposite(self,amount):
#         self.__balance += amount
#     def get_balance(self):
#         return self.__balance

# s = BankAccount(5000)
# # print(s.balance)  it is private
# print("Intial:",s.get_balance())
# s.deposite(1000)
# print("After deposite:",s.get_balance())
# Problem 11 – Inheritance
# class Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def display_person(self):
#         print("name:",self.name)
#         print("age:",self.age)
# class Student(Person):
#     def __init__(self,name,age,course):
#         super().__init__(name,age) # Meaning: Call the parent class (Person) initializer and pass name and age.
#         self.course = course
#     def display_student(self):
#         print("course",self.course)
# s = Student("Anusha",19,"cse")
# s.display_person()
# s.display_student()

# Problem 12 – Method Overriding (Medium 7/7)
# Concept: Method overriding means a child class provides its own implementation of a method already defined in the parent class.
# class Animal:
#     def sound(self):
#         print("Animal make a sound")
# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")
# d = Dog()
# d.sound()

# Problem 12 – Method Overriding (Medium 7/7)
# class Vehicle:
#     def start(self):
#         print("vehicle is starting")
        
# class Car(Vehicle):
#     def start(self):
#         print("Vechile starts with a button")
        
# c = Car()
# c.start()


        


  



        
        