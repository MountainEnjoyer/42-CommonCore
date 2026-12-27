def garden_operations(operation_number: int) -> None:
    if (operation_number == 0):
        int("abc")
    elif (operation_number == 1):
        10/0
    elif (operation_number == 2):
        open("nonexistent")
    elif (operation_number == 3):
        "abc" + 1
    else:
        print("Operation completed successfully")


def test_error_types() -> None:
    for i in (0, 1, 2, 3, 4):
        print(f"Testing garden_operations({i})")
        try:
            garden_operations(i)
        except (ValueError, ZeroDivisionError,
                FileNotFoundError, TypeError) as err:
            print(f"Caught: {err}")


if __name__ == "__main__":
    print("=== STARTING ERROR TEST")
    test_error_types()
    print("=== All test completed.   ")
