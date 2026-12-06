# Q.1 Create a class (2-D vector) and use it to create another class representing a 3-D vector.
# class TwoDvector:
#     def __init__(self, i, j):
#         self.i = i
#         self.j = j

#     def show(self):
#         print(f"the vector is {self.i}i + {self.j}j")

# class ThreeDvector(TwoDvector):
#     def __init__(self, i, j, k):
#         super().__init__(i,j)
#         self.k = k

#     def show(self):
#         print(f"the vector is {self.i}i + {self.j}j + {self.k}k ")

# a = TwoDvector(4, 5)
# a.show()
# b = ThreeDvector(7, 8, 9)
# b.show()

# Q.2 Create a class ‘Pets’ from a class ‘Animals’ and further create a class ‘Dog’ from ‘Pets’.Add a method ‘bark’ to class ‘Dog’
# class Animals:
#     pass
# class pets(Animals):
#     pass
# class dog(pets):

#     @staticmethod
#     def bark():
#         print("Meow meow")
# d = dog
# d.bark()

# Q.3 Create a class ‘Employee’ and add salary and increment properties to it. Write a method
# ‘salaryAfterIncrement’ method with a @property decorator with a setter which changes
# the value of increment based on the salary.
# class employe:
#     salary = 250
#     increment = 18

#     @property
#     def salaryafterincrement(self):
#         return(self.salary + self.salary * (self.increment/100))

# e = employe()
# print(e.salaryafterincrement)

