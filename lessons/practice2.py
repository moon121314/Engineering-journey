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


# ============================================================
# THE SAFE WRAPPERS — this is what Lesson 2 was about
# ============================================================


def safe_get_first_char(text):
    try:
        return get_first_char(text)
    except ValueError:
        return "?"


def safe_convert(value):
    try:
        return convert_to_int(value)
    except ValueError:
        return 0


def safe_count_items(items):
    try:
        return count_items(items)
    except ValueError:
        return 0


print(safe_get_first_char("Moon"))  # "M"
print(safe_get_first_char(""))  # "?"
print(safe_get_first_char(42))  # "?"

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
    # Raisers — these raise on bad input
    print(get_first_char("Moon"))  # M
    print(count_items([1, 2, 3, 4]))  # 4
    print(convert_to_int("42"))  # 42

    # Safe wrappers — these never raise
    print(safe_get_first_char(42))  # ?
    print(safe_convert("abc"))  # 0
    print(safe_count_items(None))  # 0
