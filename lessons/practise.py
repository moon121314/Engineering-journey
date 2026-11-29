"""
Lesson 1 — Guard clauses practice
Author: Moon
Date: 2025-11-29

All three functions pass their manual test cases.
"""


def get_first_char(text):
    if not isinstance(text, str):
        raise ValueError("text must be a string")
    if text == "":
        raise ValueError("text cannot be empty")
    return text[0]


def count_items(items):
    if not isinstance(items, list):
        raise ValueError("items must be a list")
    return len(items)


def convert_to_int(value):
    if isinstance(value, bool):
        raise ValueError("value must be int or numeric string")
    if isinstance(value, int):
        return value
    if not isinstance(value, str):
        raise ValueError("value must be int or numeric string")
    try:
        return int(value)
    except ValueError:
        raise ValueError("value is not a number")


if __name__ == "__main__":
    print(get_first_char("moon"))  # m
    print(count_items([1, 2, 3, 4]))  # 4
    print(convert_to_int(42))  # 42
    print(convert_to_int("42"))  # 42
    print(convert_to_int("-7"))  # -7
    # convert_to_int("abc")             # ValueError: value is not a number
    # convert_to_int(3.14)              # ValueError: value must be int or numeric string
    # convert_to_int(None)              # ValueError: value must be int or numeric string
    # convert_to_int(True)              # ValueError: value must be int or numeric string
