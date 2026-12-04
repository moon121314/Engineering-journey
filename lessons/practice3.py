def get_first_char(text: str) -> str:
    if not isinstance(text, str):
        raise ValueError("text must be a string")

    if text == "":
        raise ValueError("text cannot be empty")

    return text[0]


def count_items(items: list) -> int:
    if not isinstance(items, list):
        raise ValueError("items must be a list")

    return len(items)


def convert_to_int(value: int | str) -> int:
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


# ============================================================
# THE SAFE WRAPPERS — Lesson 02
# ============================================================


def safe_get_first_char(text: str) -> str:
    try:
        return get_first_char(text)
    except ValueError:
        return "?"


def safe_convert(value: int | str) -> int:
    try:
        return convert_to_int(value)
    except ValueError:
        return 0


def safe_count_items(items: list) -> int:
    try:
        return count_items(items)
    except ValueError:
        return 0


# ============================================================
# PRACTICE: SUM POSITIVE NUMBERS
# ============================================================


def sum_positive(nums: list[int]) -> int:
    total = 0

    for num in nums:
        if num > 0:
            total += num

    return total


# ============================================================
# TESTS
# ============================================================

print(safe_get_first_char("Moon"))  # M
print(safe_get_first_char(""))  # ?
print(safe_get_first_char(42))  # ?

print(safe_convert(42))  # 42
print(safe_convert("42"))  # 42
print(safe_convert("abc"))  # 0
print(safe_convert(None))  # 0
print(safe_convert(True))  # 0
print(safe_convert(3.14))  # 0

print(safe_count_items([1, 2, 3]))  # 3
print(safe_count_items("hello"))  # 0
print(safe_count_items(None))  # 0


if __name__ == "__main__":
    # Original functions
    print(get_first_char("Moon"))  # M
    print(count_items([1, 2, 3, 4]))  # 4
    print(convert_to_int("42"))  # 42

    # Safe wrappers
    print(safe_get_first_char(42))  # ?
    print(safe_convert("abc"))  # 0
    print(safe_count_items(None))  # 0

    # Positive number tests
    print(sum_positive([1, -2, 3, -4, 5]))  # 9
    print(sum_positive([]))  # 0
    print(sum_positive([-1, -2, -3]))  # 0
