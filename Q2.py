marks = [70,80,35,100,96]
marks_tuple = tuple(marks)
print("Lists:", marks)
print("List data type:", type(marks))
print("Tuple:", marks_tuple)
print("Tuple data type:", type(marks_tuple))
print("Highest mark:",max(marks))
print("Lowest mark:",min(marks))
count = (marks[0]>=40) + (marks[1]>=40) + (marks[2]>=40) + (marks[3]>=40) + (marks[4]>=40)
print("Student score mark at least 40:", count)
valid = all(0<= mark <= 100 for mark in marks)
print("Valid marks:", valid)
marks[0] = 20
print("Updated list:", marks)
try:
    marks_tuple[0] = 20
except TypeError as e:
    print("Error:", e)