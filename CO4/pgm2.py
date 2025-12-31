class student:
    def __init__(self,name,mark1,mark2):
        self.name=name
        self.mark1=mark1
        self.mark2=mark2
    def total(self):
        return self.mark1+self.mark2  

name=input("Enter student name: ")
mark1=int(input("Enter mark 1: "))
mark2=int(input("Enter mark 2: "))
s1=student(name,mark1,mark2)
print("Name of student= ",s1.name)
print("Total Marks= ",s1.total())
