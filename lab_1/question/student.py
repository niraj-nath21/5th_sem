# A student class with attributes name, roll and marks and a method to display

class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks 

    def display(self):
        print(f"Name: {self.name}")
        print(f"Roll: {self.roll}")
        for subject, mark in self.marks.items():
            print(f"{subject}: {mark}")

