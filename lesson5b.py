# functions with parameters

def greet(name):
     print("Hi",name)
     print("Good morning",name)
     print("Good bye, let's meet tomorrow",name)
greet("Joe")
greet("William")
greet(" Sanny")
greet("Peter")

def add(num1,num2):
     sum=num1+num2
     print("The sum is:",sum)
     

add(num1=30,num2=90)
add(num1=70,num2=40)

def subtract(num1,num2):
     subtract=num1-num2
     print("The subtraction is:",subtract)

subtract(num1=200,num2=80)

def multiplication(num1,num2):
     product=num1*num2
     print("The product is:",product)

multiplication(num1=304,num2=120)

def division(num1,num2):
     division=num1/num2
     print("The division is :",division)

division(num1=120,num2=60)

def modulus(num1,num2):
     sum=num1%num2
     print("The modulus is:",sum)

modulus(num1=300,num2=20)

def simpleinterest(principle,rate,time):
     formula=principle*rate*time/100
     print("The simpleinterest is:",formula)

simpleinterest(principle=200,rate=250,time=150)

def square(side):
     area=side*4
     print("The area of a square is:",area)

square(side=30)


def area(base,height):
     formula=1/2*base*height
     print("The area of a triangle is:",formula)

area(base=80,height=200)

def floordivision(num1,num2):
     sum=num1//num2
     print("The floordivision is:",sum)

floordivision(num1=50,num2=40)

def modulusindex(weight,height):
     sum=weight/height*height
     print("The modulusindex is :",sum)

modulusindex(weight=500,height=200)