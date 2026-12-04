def greet():
    message = "Hello Moon"
    print(message)


greet()


def greet():
    message = "Hello Moon"
    return message


result = greet()
print(result)


def add_numbers(*numbers):
    print(numbers)


add_numbers(10, 20, 30, 40)


def add_numbers(*numbers):
    return sum(numbers)


print(add_numbers(10, 20, 30, 40))  # Output: 100


def display(name, *args, **kwargs):
    print(name)
    print(len(args))
    print(kwargs["role"])


display("Moon", "Python", "Django", "SQL", role="Engineer")


company = "Felna Tech"


def show_company():
    print(company)


show_company()
