def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    return

Task 1
def swap_numeric(x, y):
    # Check if both x and y are numeric (integer or float)
    if not isinstance(x, (int, float)) or not isinstance(y, (int, float)) or isinstance(x, bool) or isinstance(y, bool):
        return "-1" # Return "-1" if not numeric (booleans are considered numbers in Python but usually not desired here)

    # Print values before swapping
    print(f"Before swapping: x = {x}, y = {y}")

    # Swap values using arithmetic operations (works for both int and float)
    x = x + y # x now holds the sum of initial x and y
    y = x - y # y now holds the original value of x (x + y - y = x)
    x = x - y # x now holds the original value of y (x + y - original x = original y)

    # Print swapped values
    print(f"After swapping: x = {x}, y = {y}")

    # Note: In Python, you can also use a more direct method for swapping: x, y = y, x. 
    # The arithmetic method above fulfills the constraint of using only x and y as variables to perform the operation.


# Task 2
# Invoke the function "swap" using the following scenarios:

# - "Apple", 10
 - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10

result = swap("Apple", 10)
print(result)
-1

# - 9, 17
result_numeric_2 = swap(-9, 17)
print(result_numeric_2)
Before swapping: x = -9, y = 17
After swapping: x = 17, y = -9
None





