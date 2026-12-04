# Example 1: Basic exception handling

try:
    number = int("hello")
except ValueError:
    print("Please enter a valid number")

print("program continues")


# Example 2: Safe conversion


def safe_convert(value):
    try:
        return int(value)
    except ValueError:
        return None


print(safe_convert("25"))  # 25
print(safe_convert("hello"))  # None
print(safe_convert("100"))  # 100


# Example 3: Raise and handle an exception


def check_age(age):
    try:
        if age < 18:
            raise ValueError("Must be 18 or older")

        return "Access granted"

    except ValueError as error:
        return str(error)


print(check_age(20))  # Access granted
print(check_age(15))  # Must be 18 or older


# Example 4: Custom exception


class ProductOutOfStockError(Exception):
    pass


def purchase_product(stock):
    if stock <= 0:
        raise ProductOutOfStockError("Out of stock")

    return "Purchase successful"


# Handle the custom exception

try:
    print(purchase_product(5))
    print(purchase_product(0))
except ProductOutOfStockError as error:
    print(error)
