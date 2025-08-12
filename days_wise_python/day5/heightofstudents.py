student_heights=input("Input a list of student heights ").split()
for n in range(0,len(student_heights)):
    student_heights[n]=int(student_heights[n])
total_height=0
for height in student_heights:
    total_height += height
print(total_height)
total_of_students=0
for student in student_heights:
    total_of_students += 1
print((f"The total number of students is {total_of_students} and the total height is {total_height}"))
#(f"the total number of students is {total_of_students} and the total height is {total_height}")#(total_of_students)
average_height=round(total_height/total_of_students)
print(f"The average height is= {average_height}")
