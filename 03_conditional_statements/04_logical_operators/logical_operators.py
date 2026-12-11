# logical AND
# 1
# marks=int(input("enter your marks:"))
# attendence=float(input("enter your attendence percentage:"))
# if(marks>75 and attendence>80):
#     print("yes")
# else:
#     print("no")
# 2
# age=int(input("enter your age:"))
# salary=int(input("enter your salary:"))
# if(age>25 and salary>40000):
#     print("yes")
# else:
#     print("no")
# 3
# num=int(input("enter the number:"))
# if(num%3==0 and num%7==0):
#     print("Number is divisible by both 3&7")
# else:
#     print("not divisible")
# 4
# age=int(input("enter your age:"))
# if(age>=18 and age<=60):
#     print("age is valid")
# else:
#     print("age is not valid")
# 5
# product_price=int(input("enter the product price:"))
# stock=int(input("enter the stock quantity of product:"))
# if(product_price<10000 and stock>0):
#     print("available and within the budget")
# else:
#     print("unavailable or over budget")
# logical OR
# 1
# Maths=int(input("enter marks scored in maths:"))
# science=int(input("enter markse so]cored in science:"))
# if(Maths>90 or science>90):
#     print("well scored")
# else:
#     print("perform well next time")
# 2
# premium_member=input("do you have premium member ship(yes/no:)").lower().strip()
# purchase_price=float(input("enter the purchase amount:"))
# if(premium_member=="yes" or purchase_price>10000):
#     print("eligible for special benefits")
# else:
#     print("not eligible for special benefits")
# 3
# n=int(input("enter the number:"))
# if n%2==0 or n%5==0:
#     print("divisible")
# else:
#     print("not divisible")
# 4
# tem=float(input("enter the temperature:"))
# if tem<0 or tem>40:
#     print("extreme temperature")
# else:
#     print("normal temperature")
# 5
# dep_name=input("enter your department name:")
# if dep_name=="HR" or dep_name=="IT":
#     print("Employee belongs to IT or HR department")
# else:
#     print("Employee belongs to another department")
# LOGICAL NOT
# 1
# is_raining=False
# if not is_raining:
#     print("you can go outside")
# else:
#     print("stay inside")
# 2
# is_absent=False
# if not is_absent:
#     print("present")
# else:
#     print("absent")
# 3
# out_of_stock=False
# if not out_of_stock:
#     print("product is available")
# else:
#     print("not available")
# 4
# num=20
# if not num==0:
#     print("number is not zero")
# else:
#     print("number is zero")
# 5
# value=5
# if not value<0:
#     print("number is not negative")
# else:
#     print("number is negative")
# 6
# is_premium=False
# if not is_premium:
#     print("customer ids not premium member")
# else:
#     print("customer is premium member")
# comparison operators
# 1
# emp1=float(input("enter salary of employee 1:"))
# emp2=float(input("enter salary of employee 2:"))
# if(emp1>emp2):
#     print("employee 1 has higher salary")
# else:
#     print("employee 2 has greater salary")
# 2
# monthly_target=int(input("enter the monthly terget:"))
# sales=float(input("enter the sales of this month:"))
# if(sales>=monthly_target):
#     print("target hit")
# else:
#     print("target loss")
# 3
# age=int(input("enter your age:"))
# if(age==18):
#     print("customer's age is 18")
# else:
#     print("customer's age is above or below 18")
# 4
# product_1=float(input("enter the first product price:"))
# product_2=float(input("enter the second product price:"))
# if(product_1!=product_2):
#     print("both product have different price")
# else:
#     print("products have same price")
# 5
# marks=int(input("enter your marsk:"))
# if marks<35:
#     print("fail")
# else:
#     print("pass")
# conditional expressions(terninary operators)
# 1
# marks=int(input("enter your marks:"))
# result="pass" if marks>=35 else "fail"
# print(result)
# 2
# age=int(input("enter your age:"))
# result="adult" if age>=18 else "minor"
# print(result)
# 3
# num=int(input("enter the number:"))
# result="even" if num%2==0 else "odd"
# print(result)
# 4
# sales=int(input("enter sales of this month:"))
# result="high" if sales>50000 else "low"
# print(result)
# 5
attendence=float(input("enter you attendence percentage:"))
result="eligible" if attendence>65 else "not eligible"
print(result)