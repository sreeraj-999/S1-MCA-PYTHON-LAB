class rectangle:
    def __init__(self,l,b):
        self.l=l
        self.b=b
    def area(self):
        return self.l*self.b
    
    def __lt__(self,other):
        return self.area()<other.area()
        
print("----------Rectangle 1----------")
l1=int(input("Enter the length: "))
w1=int(input("Enter the breadth: "))

print("\n----------Rectangle 2----------")
l2=int(input("Enter the length: "))
w2=int(input("Enter the breadth: "))

r1=rectangle(l1,w1)
r2=rectangle(l2,w2)
if r1<r2:
    print("\nArea of rectangle 2 is greater")
else:
    print("\nArea of rectangle 1 is greater")
