class student:
    def __init__(self,name,rollno,marks):
        self.name=name
	self.rollno=rollno
        self.marks=marks
    def display(self):
    	print(self.name, self.rollno,self.marks)
    def update_marks(self,new_marks):
    	self.marks=new_marks
name=input("Enter student name: ")
rollno=input("Enter roll no: ")
marks=int(input("Enter marks: "))
s1=student(name,rollno,marks)
s1.display()
new_marks=int(input("Enter new marks to update: "))
s1.update_marks(new_marks)
s1.display()
