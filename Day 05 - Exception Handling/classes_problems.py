# +++++++++++ problem 1 ++++++++++++++
"""
Create a base class called Animal with a method sound() that prints "Animal makes a sound".
Create derived classes Dog and Cat that inherit from Animal and override the sound() method to
print "Dog barks" and "Cat meows" respectively.
Create another derived class Bird that inherits from Animal and overrides the sound() method to print "Bird sings".
Instantiate objects of each derived class and call their sound() methods.
"""


class Animal:
    def sound(self):
        print("Animal makes a sound")


a1 = Animal()
a1.sound()


class cat(Animal):
    pass


c1 = cat()
c1.sound()


class Dog(Animal):
    def sound(self):
        print("Dog Barks")


d1 = Dog()
d1.sound()


class Bird(Animal):
    def sound(self):
        print("Bird sings...")


b1 = Bird()
b1.sound()


# +++++++++++ problem 2 +++++++++++++

"""
Create a base class called Shape with a method area() that returns 0.
Create a derived class called Rectangle that inherits from Shape and overrides the area() method to calculate and
return the area of the rectangle (length * breadth). Instantiate an object of Rectangle and call the
area() method to display the area of the rectangle.
"""


class shape:
    def area(self):
        return 0


s1 = shape()
s1.area()
print("Area of Share: ")


class Reactangle(shape):
    def area(self):
        l = 10
        b = 20
        print(l * b)


r1 = Reactangle()
r1.area()


# +++++++++++ problem 3 +++++++++++++
"""
Create a base class called Person with properties name and age.
Create a derived class called Student that inherits from Person and adds property grade. 
Write a method in Student to display the name, age, and grade of the student.
Instantiate an object of Student and call the method to display the details.
"""


class Person:
    def _init_(self, name):
        self.name = name


class Student(Person):
    def _init_(self, name, grade):
        super()._init_(name)
        self.grade = grade

    def display(self):
        print("Name: ", self.name, "Grade: ", self.grade)


s1 = Student("Gauri", "A")
s1.display()


# +++++++++++ problem 4 +++++++++++++
"""
Create a base class called Employee with properties name and salary.
Create a derived class called Manager that inherits from Employee and
adds property department. Write a method in Manager to display the name,
salary and department of the manager.
Instantiate an object of Manager and call the method to display the details.
"""


class Employee:
    def _init_(self, name, salary):
        self.name = name
        self.salary = salary


class Manager(Employee):
    def _init_(self, name, salary, department):
        super()._init_(name, salary)
        self.department = department

    def display(self):
        print(self.name, self.salary, self.department)


m1 = Manager("Shreya", 10000, "Management")
m1.display()

# +++++++++++ problem 5 +++++++++++++
"""
Create a base class called Employee with properties name and salary.
Create a derived class called Manager that inherits from Employee and
adds property department. Write a method in Manager to display the name,
salary and department of the manager.
"""


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)


m1 = Manager("Virat", 90000, "Tech")
m1.display()
