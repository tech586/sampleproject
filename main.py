# x = -5
# y = 3
# z = x&y
# a = x|y
# b= y>>2
# # print(z)
# # print(a)
# print(b)

# #expressions
# n = (2+3*8//7**5)*(8**5)
# print(n)

# input()
# print()

# n = 20
# start = 10
# step = 3
# for a in range(start,n,step):
#     print(a,end="|")


# string = "Harry"
# for character in string:
#     print(character,end=",")

# for i in range(10):
#     if i==5:
#         continue
#     print(i,end=" ")

# sum = 0
# for i in range(1,10):
#     sum+=i
#     print("SUM:",sum)
# print(f"SUM:{sum}")

# i = 1
# while i<10:
#     print(i)
#     i+=1

# while True:
#     print("infinite loop")

# string = "  COLLEGE NAME   "
# print(string)
# print(string.strip())
#print(len(string))
# print(string[:5])
# print(string.replace("L","l"))
# print(string.replace("E","e"))
# print(string.count("E"))
# # print("U" in string)
# print(string.find("E"))

# string = "Harry potter"
# reverse = string[::-1]
# print("normal string:",string)
# print("reversed string:",reverse)

# name = input("Enter your name : ")
# age = int(input("Enter your age: "))
# print(f"my name is {name},my age is {age}")
# print("my name is {},my age is {}".format(name,age))

# n = 36
# if n>15:
#     print("you are eligible")
#     if n>30:
#         print("you are too old")
#     else:
#         print("the person is less than 30 year old")
# elif n==15:
#     print("you should be more than 15 years old to be eligible")
# else:
#     print("entered value is less than 15")

# list = [[1,2,3,4.6,True,False,"A","mother"],[True,False,"B","C"]]
# print(list[1][3])
# list1=[3,4,5]
# list2=list+list1
# print(list[:])
# for item in list:
#     print(item)
# list.append("father")
# print(list2)

# del list[2]
# print(list)

#list comprehension

#[printable for iterable in condition]

# list = [x+3 for x in range(10) if x%2==0]
# print(list)

# listofstrings = ["Apple","Banana","Carrot"]
# uppercasestrings = [string.upper() for string in listofstrings]
# print(listofstrings)
# print(uppercasestrings)

# pairs = [(x,y) for x in [1,2,3,4] for y in [3,4,6,7]]
# print(pairs)

# tuple=(4,)
# list=[4]
# print(type(tuple))
# print(type(list))

# tuple1 = (3,4,5,6,7)
# tuple2=(6,7,8,9)

# print(4 not in tuple2)

# tuple3 = tuple1*4
# print(tuple3)

# tuple3=tuple1+tuple2
# tuple1[3] =10
# print(tuple1)
# print(tuple3)
# for i in tuple1:
#     print(i)

# def greet(name="guest",place="place"):
#     print(f"Hello!! Good Morning {name},This place is {place}")

# greet("harry","india")
# greet("henry","australia")
# greet("john","USA")
# greet()

# def add(a,b,c):
#     return a+b+c

# add1 = add(2,3,4)
# print(add1)
# add2 = add(4,5,6)
# print(add2)

#lambda function

# even = lambda a:a*a
# print(even(6))
# print(even(3))

# import module1 as m1
# m1.greet("jack","USA")
# print(m1.x)
# print(m1.add(1,2,3))


# from module1 import greet,add
# greet("john","europe")
# print(add(1,2,3))

# from module2 import x
# print(x)

# import math
# print(math.sqrt(9))
# print(math.pi)

# import random
# print(random.choice([1,2,3,4,5]))

# from datetime import date,datetime
# today = date.today()
# nowtime = datetime.now()
# print(nowtime)
# print(today)

# try:
#     num = int(input())
#     print(10/num)
# except Exception as e:
#     print("error message :",e)
# else:
#     print("entered number is",num)
# finally:
#     print("finished")

# class student:
#     def __init__(self,name,place):
#         self.name = name
#         self.place = place

#     def details(self):
#         print(f"my name is {self.name} i am from {self.place}")
    
#     def person_name(self):
#         print(f"my name is {self.name}")
    
#     def person_place(self):
#         print(f"person is from {self.place}")
        
# student1 = student("john","USA")
# student2 = student("jack","australia")
# student3 = student("henry","india")
# student1.details()
# student1.person_name()
# student1.person_place()
# student2.details()
# student2.person_name()
# student2.person_place()
# student3.details()
# student3.person_name()
# student3.person_place()