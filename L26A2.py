try:
    num1=int(input("Enter your first number: "))
    num2=int(input("Enter your second number: "))
    result=num1/num2
    print("Result is", result)
except ZeroDivisionError:
    print("Division by zero is error !!")
except ValueError:
    print("Please enter valid whole numbers")
except:
    print("Wrong input")
else:
    print("No exceptions")
finally:
    print("This will execute no matter what")