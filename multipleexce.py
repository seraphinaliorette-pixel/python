try:
    num1 = int(input("enter the first number:"))
    num2 = int(input("enter the seconds number:"))
    result = num1/num2
    print("result is:", result)
except ZeroDivisionError:
    print("Division by zero is error")
except ValueError:
    print("Please enter valid whole number")
except:
    print("Wrong input")
else:
    print("No exceptions")
finally:
    print("this will execute no matter what.")