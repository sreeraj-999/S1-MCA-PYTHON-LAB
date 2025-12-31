import csv 
with open("book.csv","r") as f:
    csvr=csv.reader(f)
    print("The contents of files are: ")
    for row in csvr:
        print(row)
f.close()
with open("program4.csv","r") as f:
    col=csv.reader(f)
    print("\nThe specific columns are: ")
    for i in col:
        print(i[0],i[1],i[3])
    f.close()
