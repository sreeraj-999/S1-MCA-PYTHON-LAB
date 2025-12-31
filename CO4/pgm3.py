class student:
    def __init__(self,m1,m2):
        self.m1=m1
        self.m2=m2
    def total(self):
        return self.m1+self.m2
    
    #operator overloading for "+"
    def __add__(self,other):
        total1=self.total()
        total2=other.total()
        return total1+total2
        
print("-------Marks of the first student-------- ")
m11=int(input("Enter the marks for the first subject: "))
m12=int(input("Enter the marks for the second subject: "))

print("\n--------Marks of the second student-------- ")
m21=int(input("Enter the marks for the first subject: "))
m22=int(input("Enter the marks for the second subject: "))
s1=student(m11,m12)
s2=student(m21,m22)

print("\nTotal marks of student 1= ",s1.total())
print("Total marks of student 2= ",s2.total())

ctotal=s1+s2
print("\nCombined total of both students: ",ctotal)
