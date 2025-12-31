import datetime
current_year = datetime.date.today().year
final_year = int(input("Enter the year limit: "))
print("Leap years from current_year to final_year:",current_year,final_year)
year = current_year
while year <= final_year:
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(year)
    year =year+1
