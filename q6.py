def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    return


def find_first_negative(lst):
    index = 0
    # Loop as long as index is within the list boundaries
    while index < len(lst):
        # Check if the current element is less than 0
        if lst[index] < 0:
            return lst[index]
        index += 1  # Increment to move to the next item
    
    # If the loop finishes without returning, no negative was found
    return "No negatives"

# Example usage:
numbers = [10, 5, -3, 8, -2]
print(find_first_negative(numbers)) # Output: -3


# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]


def find_first_negative(lst):
    index = 0
    # Loop as long as index is within the list boundaries
    while index < len(lst):
        # Check if the current element is less than 0
        if lst[index] < 0:
            return lst[index]
        index += 1  # Increment to move to the next item
    
    # If the loop finishes without returning, no negative was found
    return "No negatives"

#Scenario 1
# The list provided in the scenario
my_list = [3, 5, -1, 7, -2, 8]

# Calling the function and storing the result
result = find_first_negative(my_list)

# Displaying the output
print(f"The first negative number is: {result}")


#Scenario 2
# The list provided in the scenario
my_list = [2, 10, 7, 0]

# Calling the function
result = find_first_negative(my_list)

# Displaying the output
print(result) 
# Output: No negatives
