#types and operators
print(type(10)) #int
print(type(3.12)) #float
print(type("hello")) #string

print(int("42")+1)
print(float("2.5")*2)
print(str(7)+"days")

a=17
b=5
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a**b)
print(a%b)

a= float(input("enter the first number"))
b= float(input("enter the second number"))
total = a+b
difference = a-b
product = a*b
division = a/b
print(f"{a} + {b} = {total}")
print(f"{a} - {b} = {difference}")
print(f"{a} * {b} = {product}")
print(f"{a} / {b} = {division}")