# print("hello world!")
# #level 1
# #printing the name,age,college name
# name="c shruti"
# Age=20
# College_name="sdgi"
# print("name:",name)
# print("Age:",Age)
# print("College:",College_name)
# #addition of two numbers
# a=45
# b=37
# print(a+b)
# #swapping of two numbers 
# a=10
# b=20
# print("before swapping a:",a,"b:",b)
# a,b=b,a  
# print("after swapping a:",a,"b:",b)
# #area of rectangle
# length=10
# breadth=15
# area=length*breadth
# print("area=",area)
# #area of circle
# pie=3.14
# r=7
# print("area of circle:",pie*r*r)
# #simple interest 
# p=5000
# r=6
# t=5
# si=(p*r*t)/100
# print("SI=",si)
# print("TA=",p+si)
# #average of five numbers
# avg=(10+20+30+40+50)/2
# print(avg)
# #mintues into hours and mintues
# min=150
# hours=min//60
# r_min=min%60
# print("hours=",hours,"mintues=",r_min)
# #converting celsius into fahrenhiet
# c=37
# f=(c*9/5)+32
# print("fahrenhiet=",f)
# #total bill and average price
# p1=250
# p2=350
# p3=400
# total=p1+p2+p3
# average=total/3
# print("total price=",total)
# print("average price=",average)
# #level 2
# #Arithmetic operations
# a=int(input("enter the value of a:"))
# b=int(input("enter the value of b:"))
# print("addition=",a+b)
# print("subtraction=",a-b)
# print("multiplication=",a*b)
# print("division=",a/b)
# print("floor division=",a//b)
# print("modulo=",a%b)
# print("exponential=",a**b)
#  calculate total marks and percentage
# english=int(input("enter the marks of english:"))
# hindi=int(input("enter the marks of hindi:"))
# maths=int(input("enter the marks of maths:"))
# social=int(input("enter the marks of social:"))
# biology=int(input("enter the marks of biology:"))
# total_marks=(english+hindi+maths+social+biology)
# percentage=(total_marks/500)*100
# print("total marks=",total_marks)
# print("percentage=",percentage)
# days=int(input("enter the no of days:"))
# years=days//365
# remaining_days=days%365

# weeks=remaining_days//7
# days=remaining_days%7
# print("years=",years)
# print("weeks=",weeks)
# print("days =",days)
# exchange the value of three variables
# a=10
# b=20
# c=30
# a,b,c=c,a,b
# print(a,b,c)
# BMI(body mass index)
# weight=float(input("enter your weigth:"))
# height=float(input("enter your heigth:"))
# BMI=weight/height**2
# print("BMI=",BMI)
# finding the last digit of the given number
# num=8790369731
# last_digit=num%10
# print("the last number is:",last_digit)
# reverse a two digit number without converting into a string
# num=int(input("enter the two digit number:"))
# first=num//10
# last=num%10
# reverse=last*10+first
# print("the reversed number is:",reverse)
# level 3
# extract each digit of a four digit number 
# num=int(input("enter the number:"))
# a=num//1000
# b=(num//100)%10
# c=(num//10)%10
# d=num%10
# print("thousands=",a)
# print("hundrends=",b)
# print("tens=",c)
# print("ones=",d)
# sum of digits of a numbers
# n=int(input("enter the number:"))
# a=n//1000
# b=(n//100)%10
# c=(n//10)%10
# d=n%10
# print("the sum fo digits=",a+b+c+d)
# palindrome
# n=int(input("enter the number:"))
# temp=n
# rev=0
# while n>0:
#     digit=n%10
#     rev=rev*10+digit
#     n=n//10

# if temp==rev:
#     print("palindrome")
# else:
#     print("not palindrome")
# diff between largest and smallest digit in a number
# n=int(input("enter the number:"))
# largest=0
# smallest=9

# while n>0:
#     digit=n%10
#     if digit>largest:
#         largest=digit
#     if digit<smallest:
#         smallest=digit
#     n=n//10

# print("difference=",largest-smallest)
