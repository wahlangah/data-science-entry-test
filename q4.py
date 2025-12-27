def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    return


def reverse_string(s):
    """
    Takes a string s and returns it reversed.
    """
    # Ensure the input is a string
    if not isinstance(s, str):
        raise TypeError("Input must be a string.")
    
    # [start:stop:step] - Setting step to -1 reverses the sequence
    return s[::-1]

# Example usage:
word = "Python"
reversed_word = reverse_string(word)
print(f"Original: {word} -> Reversed: {reversed_word}")


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"


def string_reverse(s):
    if not isinstance(s, str):
        return "Input must be a string."
    return s[::-1]

# Scenario 1: "Hello World"
result1 = string_reverse("Hello World")
print(f"Scenario 1: {result1}")


# Scenario 2: "Python"
result2 = string_reverse("Python")
print(f"Scenario 2: {result2}")