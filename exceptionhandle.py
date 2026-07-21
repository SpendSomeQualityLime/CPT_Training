'''
x=int(input("enter the number:"))
y=int(input("enter the number:"))
try:
    print(x/y)
except ZeroDivisionError as e:
    print(e)
except ValueError as e:
    print(e)
finally:
    print("done") 


try:
    a=int(input("enter the number:"))
    print(a)
except ValueError as e:
    print(e)
else:
    print("done") 

a=int(input("enter the number:"))
b=int(input("enter the number:"))
try:
    print(a/b)
except ZeroDivisionError as e:
    print(e) '''

a= int(input('enter the number:'))
if a< 0:
    raise ValueError("Number is -ve")
else:
    print(a)