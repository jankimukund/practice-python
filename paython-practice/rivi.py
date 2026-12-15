# import math
# import random

# print(math.sqrt(25))
# print(random.randint(1,10))
# name="janki"
# age=78
# is_adult=True
# height=1.53
# print(name)
# print(type(height))

# a=9
# b=90
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a%b)

# text="python programing"
# print(text.upper())
# print(text.capitalize())
# print(text[0:9])
# print(text.replace("python","janki khunt"))

# marks=99
# if marks>=100:
#     print ("rank 3")
# elif marks>=80:
#     print("rank 2")
# elif marks>=99:
#     print("rank 1")    
# else:
#     print("fail")  

# for i in range(1,6):
#     print ("Number:",i)  

# count = 1
# while count <=3:
#     print("hello", count)
#     count +=1

# fruits=["apple","banana","orange"]
# fruits.append("grape")
# print(fruits[1]) 
# print(fruits)

# student={
#     "name":"janki",
#     "city":"rajkot",
#     "roll no.":1
# }
# print(student["roll no."])


# def greet_user(username):
#     return f"Namstee {username},python ma swagat che"      
# message = greet_user("janki")
# print(message)      


# try:
#     num =int(input("enter a number"))
#     print("tamaro number:",num)
# except ValueError:
#     print ("bhul! fakta number j lakho,text nahhi")

# with open("notes.txt","w")as file:  
#     file.write("aje me python file handling sikhyu")
# with open ("notes.txt","r")as file:
#     content=file.read()
#     print(content)

# squares=[x**2 for x in range(1,6)]
# print(squares)

# evens=[x for x in range(1,11)if x % 2==0]
# print(evens)

# numbers=[1,2,3,4,5,6,7,8,9,10]

# doubled=list(map(lambda x:x*2,numbers))
# print(doubled)

# greater=list(filter(lambda x:x>=5,numbers))
# print(greater)

# def total_sum(*args):
#     return sum(args)
# print(total_sum(1,2,3,4,5))

# def user_profile(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}:{value}")

# user_profile(name="janki",age=25,city="rajkot")        

# class developer:
#     def __init__(self, name, language):
#         self.name=name
#         self.language=language
        
#     def code(self):
#         print(f"{self.name} is coding in {self.language}")

# class FrontendDeveloper(developer):
#     def code(self):
#         print(f"{self.name} is coding in {self.language} and creating UI")

        
# dev1=developer("mukund","python")
# dev2=FrontendDeveloper("janki","python")
# dev1.code()
# dev2.code()

def admin_only(func):
    def wrapper(user_role,*args, **kwargs):
        if user_role=="admin":
            return func(user_role,*args,**kwargs)
        else:
            return "access denied"   
    return wrapper 

@admin_only
def delete_user(user_role):
    print(f"user deleted")

delete_user("admin")   

