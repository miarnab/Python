a=int(input("enter first number"))
b=int(input("enter second number"))
sum=a+b
print("The sum of the two numbers is",sum)
if a>b:
    difference=a-b
    print("The difference of the two numbers is",difference)
else:
    difference=b-a
    print("The difference of the two numbers is",difference)
multiplication=a*b
print("The multiplication of the two numbers is",multiplication)
if a>b & b!=0:
    quotient=a/b
    remainder=a%b
    print("The quotient of the two numbers is",quotient)
    print("The remainder of the two numbers is",remainder)
elif b>a & a!=0:
    quotient=b/a
    remainder=b%a
    print("The quotient of the two numbers is",quotient)
    print("The remainder of the two numbers is",remainder)
else:
    print("The division is not possible")