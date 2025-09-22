num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("\nResults:")
print(f"Sum: {num1 + num2}")
print(f"Difference: {num1 - num2}")
print(f"Product: {num1 * num2}")
print(f"Quotient: {num1 / num2 if num2 != 0 else 'Undefined (division by zero)'}")
