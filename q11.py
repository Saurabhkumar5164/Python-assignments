try:
    print("Outer Try Block")

    try:
        num = int(input("Enter a number: "))
        result = 100 / num
        print("Result =", result)

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    except ValueError:
        print("Error: Please enter a valid integer.")

finally:
    print("Outer Finally Block Executed")