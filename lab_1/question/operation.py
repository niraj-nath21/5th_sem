# method to calculate the total and average marks
import student as stu

def calculate_total(student):
    total = sum(student.marks.values())
    return total

def calculate_average(student):
    total = calculate_total(student)
    average = total / len(student.marks.values())
    return average

