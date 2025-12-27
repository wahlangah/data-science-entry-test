def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """
    return


def replace_occurrences(lst, find_val, replace_val):
    """
    Searches for all occurrences of find_val in lst and replaces them with replace_val.
    """
    # Iterate through the list by index to modify it in place
    for i in range(len(lst)):
        if lst[i] == find_val:
            lst[i] = replace_val
            
    return lst



# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
# - ["apple", "banana", "apple"], "apple", "orange"


# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5

def find_and_replace(lst, find_val, replace_val):
    for i in range(len(lst)):
        if lst[i] == find_val:
            lst[i] = replace_val
    return lst

# Scenario: [1, 2, 3, 4, 2, 2], 2, 5
original_list = [1, 2, 3, 4, 2, 2]
result = find_and_replace(original_list, 2, 5)

print(result)
# Output: [1, 5, 3, 4, 5, 5]


# Invoke the function "find_and_replace" using the following scenarios:
# - ["apple", "banana", "apple"], "apple", "orange" 

def find_and_replace(lst, find_val, replace_val):
    for i in range(len(lst)):
        if lst[i] == find_val:
            lst[i] = replace_val
    return lst

# Scenario: ["apple", "banana", "apple"], "apple", "orange"
fruits = ["apple", "banana", "apple"]
result = find_and_replace(fruits, "apple", "orange")

print(result)
# Output: ["orange", "banana", "orange"]