students = {"Anu": 85, "Ravi": 90, "Minu": 75, "Sara": 88, "Tom": 94}
print("Dictionary:", students)
print("Marks of Sara:", students["Sara"])
students["Kiran"] = 80
students["Minu"] = 82
print("After adding Kiran and updating Minu:", students)
del students["Tom"]
print("After deleting Tom:", students)
print("Names of all students:", list(students.keys()))
print("Keys:", list(students.keys()))
print("Values:", list(students.values()))
print("Sorted by values:", dict(sorted(students.items(), key=lambda x: x[1])))
print("Sorted by keys:", dict(sorted(students.items())))
highest = max(students, key=students.get)
print("Student with highest marks:", highest, "-", students[highest])
new_students = {"Anusha": 85, "Navin": 70, "Libin": 75}
students.update(new_students)
print("After merging two dictionaries:", students)
