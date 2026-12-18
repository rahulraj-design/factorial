# def sum_function():
#     a=3
#     b=5
#     c=a+b
#     return c
# print("sum=",sum_function())

# def cube_function():

#     a=3
#     b=a*a*a
#     return b
# print("cube=",cube_function())

# Sum of 2 num

# def add(a,b):
#     sum=a+b
#     return sum
# print(add(4,2))

#Area of rectangle

# def rect(length,width):
#     area=length*width
#     return area
# print(rect(2,4))

#keyword argument
# def student(name,age,city):
#     return(name,age,city)
# print("Details:",student(name="Rahul",age=20,city="Ernakulam"))

#simple interest

# def simple_interest(p,t,r):
#     return(p*t*r)/100
# print("simple_interest:",simple_interest(p=1,t=4,r=3))

#default argument

# def greet(name,message="Good morning"):
#     return(name,message)
# print("greet:",greet("Rahul"))

# def bill(amount,tax=18):
#     return(amount+tax)
# print("bill:",bill(1000))

# #variable length argument

# def total(*number):
#     sum=0
#     for i in number:
#         sum+=i
#         return sum
#     print("Total:",total(10,20,30,40))

# def find_max(*number):
#     return number
# print("max:",max(find_max(10,20,30,40)))

#Variable length keyword

def profile(**details):
    return details
print("details:",profile(name="Rahul",Age=20,course="Data Analytics"))