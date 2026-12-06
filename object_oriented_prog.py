# Q.1 create a class of programmer

# class programmer:
#     company = "microsoft"
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

# p1 = programmer("rohan", 100000)
# print(p1.name, p1.salary, p1.company)

# Q.2 create a class of calculator

# class Calculator:
#     def __init__(self, n):
#         self.n = n

#     def square(self):
#         print(f"The square is {self.n*self.n}")

#     def cube(self):
#         print(f"The cube is {self.n*self.n*self.n}")
    
#     def squareroot(self):
#         print(f"The squareroot is {self.n**1/2}")

# a = Calculator(6)
# a.square()
# a.cube()
# a.squareroot()

# Q.3 create a class with a class attribute

# class Demo:
#     a = 4

# o = Demo()
# print(o.a)
# o.a = 0
# print(o.a)

# Q.4 static method in q.2

# class Calculator:
#     def __init__(self, n):
#         self.n = n

#     def square(self):
#         print(f"The square is {self.n*self.n}")

#     def cube(self):
#         print(f"The cube is {self.n*self.n*self.n}")
    
#     def squareroot(self):
#         print(f"The squareroot is {self.n**1/2}")

#     @staticmethod
#     def greet():
#         print("Hello, how are you?")

# a = Calculator(6)
# a.square()
# a.cube()
# a.squareroot()
# a.greet()

# Q.5 create a class of train and which has a method to book tickets and show available seats

# from random import randint

# class Train:
#     def __init__(self, trainNo):
#         self.trainNo = trainNo

#     def book(self, fro, to):
#         print(f"Ticket is booked in train no: {self.trainNo} from {fro} to {to}")

#     def getstatus(self):
#         print(f"Train No: {self.trainNo}is running on time ")

#     def getfare(self, fro, to):
#             print(f"Fare ticket in trani no: {self.trainNo} from {fro} to{to} is {randint(251, 1051)}")


# t = Train(12345)
# t.book("Mumbai", "Delhi")
# t.getstatus()
# t.getfare("Mumbai", "Delhi")

# Q.6 Trying to change the self parameter inside a class to something else

# from random import randint

# class Train:
#     def __init__(slf, trainNo):
#         slf.trainNo = trainNo

#     def book(slf, fro, to):
#         print(f"Ticket is booked in train no: {slf.trainNo} from {fro} to {to}")

#     def getstatus(slf):
#         print(f"Train No: {slf.trainNo}is running on time ")

#     def getfare(slf, fro, to):
#             print(f"Fare ticket in trani no: {slf.trainNo} from {fro} to{to} is {randint(251, 1051)}")


# t = Train(12345)
# t.book("Mumbai", "Delhi")
# t.getstatus()
# t.getfare("Mumbai", "Delhi")