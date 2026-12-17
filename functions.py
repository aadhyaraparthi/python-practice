marks = [85, 90, 75, 95, 80]

print("Total:", sum(marks))
print("Maximum:", max(marks))
print("Minimum:", min(marks))
print("Length:", len(marks))

def welcome():
    print("Welcome to Student Management")

welcome()

def student(name, age):
    print("Name:", name)
    print("Age:", age)

student("Ravi", 20)

def details(name, branch):
    print(name, branch)

details("Priya", "CSE")
details(branch="CSE", name="Ravi")

def college(name="ANITS"):
    print("College:", name)

college()
college("ABC College")

def calculate(a, b):
    return a + b

print("Addition:", calculate(10, 20))

def total_marks(*args):
    print("Total Marks:", sum(args))

total_marks(80, 90, 85, 95)

def student_info(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

student_info(name="Ravi", branch="CSE", age=20)

x = 100

def scope():
    y = 50
    print("Global:", x)
    print("Local:", y)

scope()

def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)

print("Factorial:", factorial(5))

square = lambda x: x * x

print("Square:", square(5))

numbers = [1, 2, 3, 4]

result = list(map(lambda x: x * 2, numbers))
print("Map:", result)

result = list(filter(lambda x: x % 2 == 0, numbers))
print("Filter:", result)

from functools import reduce

result = reduce(lambda a, b: a + b, numbers)
print("Reduce:", result)

def outer():
    message = "Hello"

    def inner():
        print(message)

    return inner

greet = outer()
greet()

def decorate(func):
    def wrapper():
        print("Before Function")
        func()
        print("After Function")
    return wrapper

@decorate
def display():
    print("Student Details")

display()
