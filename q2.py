a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Before Swapping")
print("a =", a)
print("b =", b)

a, b = b, a  # Right-side values are evaluated first, then assigned to left-side variables

print("\nAfter Swapping")
print("a =", a)
print("b =", b)