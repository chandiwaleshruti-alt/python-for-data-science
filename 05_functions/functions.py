# 1
# def greet():
#     print("hello world!")

# greet()
# 2
# def name():
#     print("shruti")

#3
# def greet(name):
#     print("hello",name)

# greet("shruti")
# 4
# def print_num(a):
#     print(a)

# print_num(5)
# 5
# def calc_sum(a,b):
#     sum=a+b

# print(calc_sum(9,1))
# 6
# def calc_sum(a,b,c):
#     sum=a+b+c
#     return sum

# print(calc_sum(3,3,3))
# 7
# def check_num(n):
#     if n%2==0:
#         print("even")
#     else:
#         print("odd")

# check_num(7)
# 8
# def find_largest(a,b):
#     if a>b:
#         print("a is greater")
#     else:
#         print("b is greater")

# find_largest(14,34)
# find_largest(0,-1)
# find_largest(10,100)
# 9
# def info(name,age):
#     return name,age

# print(info("shruti",20))
# person_name,person_age=info("shruti",20)
# print(person_name,person_age)
# 10
# def country_name(country="INDIA"):
#     print(country)
#     return country

# country_name("USA")
# 11
# def calc_avg(a,b,c):
#     sum=a+b+c
#     avg=sum/3
#     return avg

# print(calc_avg(98,99,95))
# 12
# def multiply(n,multiplier):
#     return n*multiplier

# print(multiply(5,4))
# 13
# def fact_num(n):
#     fact=1
#     for i in range(1,n+1,1):
#         fact=fact*i
        
#     return fact

# print(fact_num(5))
# 14
# def eligibility(age):
#     if age>=18:
#         print("eligible")
#     else:
#         print("not eligible")

# eligibility(18)
# 15
# def divisibility(n):
#     if n%5==0 and n%10==0:
#         print("divisible by 5&10")
#     else:
#         print("not divisible")

# divisibility(5)
# 16
# def print_n(n):
#     for i in range(1,n+1,1):
#         print(i)

# print_n(10)
# print_n(100)
# 17
# def calc_sum_n(n):
#     sum=0
#     for i in range(1,n+1,1):
#         sum=sum+i
#     print(sum)

# calc_sum_n(100)
# 18
# def count_even(n):
#     count=0
#     for i in range(1,n+1):
#         if i%2==0:
#             count=count+1
        
#     print(count)

# count_even(10)
# 19
# def count_num(n):
#     count1=0
#     count2=0
#     count3=0
#     for i in range(1,n+1):
#        if i%3==0 and i%5==0:
#             count1=count1+1
#        if i%3==0 and i%5!=0:
#             count2=count2+1
#        if i%3!=0 and i%5==0:
#            count3=count3+1
#     print(count1)
#     print(count2)
#     print(count3)

# count_num(30)
# 20
def second_largest(numbers):
    largest=numbers[0]
    second=None
    for i in numbers:
        if i>largest:
            second=largest
            largest=i
        elif i<largest and (second is None or i>second):
            second=i
            
    print(second)

second_largest([10,20,30,40,50,60])
second_largest([10,20,30,40,50,60,60])
second_largest([10,10,10,10])


