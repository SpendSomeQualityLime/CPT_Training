'''
while True:
    try:
        a=int(input("enter the number:"))
        if a == 4:
            print("you won")
            break;
    finally:
        if a != 4:
            print("Try Again")'''

while True:
    try:
        a=int(input("enter the number:"))
        print(a)
        break;
    except ValueError as e:
        print(e)