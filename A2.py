try:
    num1, num2 = eval(input("Enter two numbers, seperated by a commma: "))
    result =  num1 / num2
    print("Result is", result)

except ZeroDivisionError:
    print("Division by zero is error !!")

except SyntaxError:
    print("Syntax Error !!")

except:
    print("Wrong Input")

else:
    print("No exceptions")

finally:
    print("Created by Smera Sutar")
