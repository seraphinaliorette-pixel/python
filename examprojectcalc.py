def add(a, b):
    print(a + b)

def sub(a, b):
    print(a - b)

def mul(a, b):
    print(a * b)

def div(a, b):
    print(a/b)

try:
    a = int(input("Hello welcome to the calculator, enter number one. \n"))
    b = int(input("That's an awesome number, enter number two. \n"))
    picking = input("Please pick either addition, subtraction, multiplication or division.")
    if picking == "add":
        add(a, b)
    elif picking == "sub":
        sub(a, b)
    elif picking == "mul":
        mul(a, b)
    else:
        div(a, b)
except ValueError:
    print("That is not a valid number.")
except ZeroDivisionError:
    print("Please don't put zero as it will run infinitely.")