###########         Q1        #########3###
age=int(input("input your age : "))
height= int(input("input your height in cm : "))
if age >= 12 and height >=140:
    print("you are able to ride the roller ")
else:
    print("you can't ride the roller")


##########     Q2       ################
light = input("light : ")
if light == "red":
    print("stop")
elif light == "yellow":
    print("be ready")
elif light == "green":
    print("go")
else:
    print("invalid light colour")


###########      Q3   ###############
number = int(input("season num"))
match number:
    case 1:
        print("spring")
    case 2:
        print("summer")
    case 3:
        print("autumn")
    case 3:
        print("winter")


#############     Q4        #############
username= input("username : ")
password= input("password : ")
if username == "admin":
    if password == "pass123":
        print("LOGIN SUCCESS")
    else:
        print("wrong password")
else:
    print("invalid username and password")
    


############              Q5       #########33
age = int(input("Enter your age: "))
income = int(input("Enter your monthly income: "))
credit_score = int(input("Enter your credit score: "))

if age < 21 or age > 60:
    print("Loan not approved: Age must be between 21 and 60.")
elif income < 30000:
    print("Loan not approved: Monthly income must be at least 30,000.")
elif credit_score < 700:
    print("Loan not approved: Credit score must be at least 700.")
else:
    print("Loan approved!")


##########     Q6       #################
age = int(input("Enter your age: "))
membership = input("Do you have a membership card? (yes/no): ").lower()

if age < 12:
    price = 0
else:
    if age <= 60:
        if membership == "yes":
            price = 150
        else:
            price = 200
    else:
        price = 100

print("Ticket price is Rs.", price)


############     Q7      ###############
salary = float(input("Enter your salary: "))
years = int(input("Enter your years of service: "))

if years > 5:
    bonus = salary * 0.05
    print("Bonus amount:", bonus)
else:
    print("No bonus (service less than or equal to 5 years)")


###########       Q8     #############
import math

radius = float(input("Enter the radius of the circle: "))
area = math.pi * radius ** 2

print("Area of the circle is:", area)


############       Q9 ##############
age = int(input("Enter age: "))
gender = input("Enter gender (M/F): ").upper()
days = int(input("Enter number of days worked: "))

wage_per_day = 0

if age >= 18 and age < 30:
    if gender == "M":
        wage_per_day = 700
    elif gender == "F":
        wage_per_day = 750
elif age >= 30 and age <= 40:
    if gender == "M":
        wage_per_day = 800
    elif gender == "F":
        wage_per_day = 850
else:
    print("Invalid age for wage calculation")

if wage_per_day > 0:
    total_wage = wage_per_day * days
    print("Total wage is:", total_wage)


##############        Q10           ####################
num = int(input("Enter a number: "))

if num % 3 == 0 and num % 5 == 0:
    print("Fizz Buzz")
elif num % 3 == 0:
    print("Fizz")
elif num % 5 == 0:
    print("Buzz")
else:
    print(num)