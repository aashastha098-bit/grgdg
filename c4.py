# Expression Class
# Object-Oriented Programming - 2

class Expression:
    # Constructor to initialize num1, num2, num3
    def __init__(self, num1, num2, num3):
        self.num1 = num1
        self.num2 = num2
        self.num3 = num3

    # Method to calculate the addition of three numbers
    def add_numbers(self):
        result = self.num1 + self.num2 + self.num3
        return result

    # Method to print the result
    def display_result(self):
        print(f"The sum of {self.num1}, {self.num2}, and {self.num3} is: {self.add_numbers()}")


# Create objects and implement the method
obj1 = Expression(5, 10, 15)
obj1.display_result()

obj2 = Expression(20, 30, 40)
obj2.display_result()
