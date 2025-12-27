class Car:
    """
    Task 1
    - Define a class named Car with attributes: make, model, year
    - Initialize these attributes in the __init__ method
    - Add a method named describe_car() that prints information about the car as "Year Make Model"
    """

    def describe_car(self):
        print("")


class Car:
    def __init__(self, make, model, year):
        """Initialize make, model, and year attributes."""
        self.make = make
        self.model = model
        self.year = year

    def describe_car(self):
        """Print a neatly formatted description."""
        print(f"{self.year} {self.make} {self.model}")

# Example usage:
my_car = Car("Toyota", "Corolla", 2022)
my_car.describe_car()
# Output: 2022 Toyota Corolla


# Task 2
# Create an instance of the Car class with the following attributes and call describe_car method:
# - Make: Toyota, Model: Corolla, Year: 2020

class Car:
    def __init__(self, make, model, year):
        """Initialize make, model, and year attributes."""
        self.make = make
        self.model = model
        self.year = year

    def describe_car(self):
        """Print a neatly formatted description."""
        print(f"{self.year} {self.make} {self.model}")


# Creating the instance
my_car = Car("Toyota", "Corolla", 2020)

# Calling the method
my_car.describe_car()
# Output: 2020 Toyota Corolla