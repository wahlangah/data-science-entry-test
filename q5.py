def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    return

def is_divisible(num, divisor):
    """
    Checks if num is divisible by divisor.
    Returns True if it is, False otherwise.
    """
    # Check if both inputs are numeric (int or float)
    if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        raise TypeError("Both num and divisor must be numeric.")
    
    # Avoid DivisionByZero error
    if divisor == 0:
        return False
        
    # If remainder is 0, it is divisible
    return num % divisor == 0


# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3


def check_divisibility(num, divisor):
    if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        return "Inputs must be numeric."
    if divisor == 0:
        return False
    return num % divisor == 0

# Scenario 1: 10, 2
result1 = check_divisibility(10, 2)
print(f"Is 10 divisible by 2? {result1}")

# Scenario 2: 7, 3
result2 = check_divisibility(7, 3)
print(f"Is 7 divisible by 3? {result2}")