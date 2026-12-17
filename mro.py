class Person:
    def show(self):
        print("Person")

class Student(Person):
    def show(self):
        super().show()
        print("Student")

class Employee(Person):
    def show(self):
        super().show()
        print("Employee")

class Assistant(Student, Employee):
    def show(self):
        super().show()
        print("Assistant")

a = Assistant()

a.show()

print("MRO:")
print([c.__name__ for c in Assistant.__mro__])
