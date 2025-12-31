class student:
    def __init__(self,name):
        self.name=name 
    def display(self):
        print("Name= ",self.name)
class MCAStudent(student):
    def __init__(self,name,sem):
        super().__init__(name)
        self.sem=sem
    def show_details(self):
        self.display()
        print("Semester= ",self.sem)      
name=input("Enter the student name: ")
sem=input("Enter the semester: ")
s=MCAStudent(name,sem)
print("Student details are: ")
s.show_details()
