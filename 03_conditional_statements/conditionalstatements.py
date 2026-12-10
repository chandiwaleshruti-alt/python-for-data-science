# pass or fail
# marks=int(input("enter your marks:"))
# if(marks>35):
#     print("pass")
# else:
#     print("fail")
# simple if
# 1
# count=int(input("enter the count of dataset record:"))
# if(count>1000):
#     print("large dataset")
# 2
# marks=int(input("enter the marks:"))
# if(marks>90):
#     print("excellent")
# 3
# price=int(input("enter the product price:"))
# if(price>5000):
#     print("expensive")
# 4
# temp=float(input("enter the value:"))
# if(temp>40):
#     print("too hot")
# 5
# revenue=int(input("enter the annual revenue:"))
# if(revenue>1000000):
#     print("exceeds")
# if and else
# 1
# num=int(input("enter the value:"))
# if(num>=0):
#     print("positive")
# else:
#     print("negative")
# 2
# marks=int(input("enter your marks:"))
# if(marks>=35):
#     print("pass")
# else:
#     print("fail")
# 3
# amount=int(input("enter the total purchased price:"))
# if(amount>=5000):
#     print("discount eligible")
# else:
#     print("not eligible")
# 4
# salary=int(input("enter your salary:"))
# if(salary>30000):
#     print("good")
# else:
#     print("work hard")
# 5
# num=int(input("enter the number:"))
# if(num%2==0):
#     print("even")
# else:
#     print("odd")
# if-else-elif
# 1
# age=int(input("enter your age:"))
# if(age<18):
#     print("minor")
# elif(age<=40):
#     print("young")
# elif(age<=60):
#     print("middle aged")
# else:
#     print("senior")
# 2
# salary=int(input("enter your salary:"))
# if(salary<20000):
#     print("low")
# elif(salary<=50000):
#     print("medium")
# else:
#     print("high")
# marks=int(input("enter your marks:"))
# if(marks>90):
#     print("grade A")
# elif(marks>=75):
#     print("grade B")
# elif(marks>=60):
#     print("grade C")
# elif(marks>=35):
#     print("grade D")
# else:
#     print("fail")
# 4
# sa=int(input("enter the monthly sales:"))
# if(sa<10000):
#     print("low")
# elif(sa<=50000):
#     print("medium")
# elif(sa<=100000):
#     print("high")
# else:
#     print("excellent")
# 5
# tem=int(input("enter the temperature:"))
# if(tem<10):
#     print("very cold")
# elif(tem<=20):
#     print("cold")
# elif(tem<=30):
#     print("normal")
# elif(tem<=40):
#     print("hot!!")
# else:
#     print("very hot!!!!")
# nested if 
# 1
# num=int(input("enter the number:"))
# if(num>0):
#     print("positive")
#     if(num%2==0):
#         print("even")
#     else:
#         print("odd")

# else:

#     if(num<0):
#         print("negative")
#     else:
#         print("zero")
# 2
# age=int(input("enter your age:"))
# if(age>=18):
#     cs=input("Are you a citizen(yes/no):").strip().lower()
#     if(cs=="yes"):
#         print("yes")
#         vc=input("do you have voter id(yes/no)").strip().lower()
#         if(vc=="yes"):
#             print("eligible to vode")
#         else:
#             print("voter id required")
#     else:
#         print("not eligible")
    
# else:
#     print("underage")  
# 3  
# age=int(input("enter your age:"))
# if(age>21):
#     print("yes")
#     salary=int(input("enter your salary:"))
#     if(salary>25000):
#         print("eligible")
#     else:
#         print("salary insufficient")
# else:
#     print("not eligible")
# 4
# marks=int(input("enter the marks:"))
# if(marks>35):
#     print("passed")
#     if(marks>85):
#         print("grant award")
#     else:
#         print("improve")
# else:
#     print("fail")
# 5
# customer=input("enter whether customer owns premium membership:").lower()
# if customer=="yes":
#     print("premium member")
#     purchase=int(input("enter the purchase amount:"))
#     if(purchase>5000):
#         print("grant discount")
#     else:
#         print("add more items")
# else:
#     print("not a premium member")
# 6
# entrance_score=int(input("enter your score:"))
# if(entrance_score>75):
#     print("valid")
#     graduation_marks=int(input("enter your graduation marks:"))
#     if(graduation_marks>65):
#         print("eligible for admission")
#     else:
#         print("marks not match the criteria")
# else:
#     print("not eligible")
# 7 SUPPOSE THE PRODUCT IS LAPTOP
# product=input("is the product available(yes/no)").strip().lower()
# if product=="yes":
#     print("available")
#     budget=float(input("enter the your budget:"))
#     price=float(input("enter the products price:"))
#     if(price<=budget):
#         print("can be purchased")
#     else:
#         print("budget exceeded")
# else:
#     print("product not available")
# logical 