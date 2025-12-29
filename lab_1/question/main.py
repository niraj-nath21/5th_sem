# creat an object calculate the result and display

from student import Student
from operation import calculate_total, calculate_average

# Display student details
s1 = Student("Ram", 32, {'Math': 85, 'Science': 90, 'English': 78})
s1.display()

# Calculate and display total and average marks
total_marks = calculate_total(s1)
average_marks = calculate_average(s1)
print("Total Marks:", total_marks)
print("Average Marks:", average_marks)