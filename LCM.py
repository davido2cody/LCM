import math

# Function to calculate LCM
def find_lcm(a, b):
    return abs(a * b) // math.gcd(a, b)

# --- Main program ---
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

lcm = find_lcm(num1, num2)
print(f"The LCM of {num1} and {num2} is: {lcm}")
