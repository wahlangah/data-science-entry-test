def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    return

def update_dictionary(dct, key, value):
    """
    Updates a dictionary with a new key-value pair.
    Prints the original value if the key already exists.
    """
    # Check if the key is already present
    if key in dct:
        print(f"Original value: {dct[key]}")
    
    # Update the dictionary (works for both new and existing keys)
    dct[key] = value
    
    return dct


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26

# Scenario 1: Empty dictionary, new key-value pair
result1 = update_dictionary({}, "name", "Alice")
print("Result 1:", result1)

print("-" * 20)


# Scenario 2: Existing key, updating the value
result2 = update_dictionary({"age": 25}, "age", 26)
print("Result 2:", result2)

