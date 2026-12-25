def garden_operations(operation_number: int) -> None:
    if (operation_number == 0):
        i = int("abc")
    elif (operation_number == 1):
        res = 10/0
    elif (operation_number == 2):
        file = open("nonexistent")
    elif (operation_number == 3):
        result = "abc" + 1
    else:
        return

def input_temperature(temp_str: str) -> None:
    temp = int(temp_str)
    if (temp >= 0 and temp <= 40):
        return temp
    elif (temp > 40):
        raise Exception("Temperature is too hot for the plant's growth.")
    elif (temp < 0):
        raise Exception("Temperature is too cold for the plant's growth.")

def test_temperature() -> None:
    print(f'Testing with "25":')
    print(f'{input_temperature("25")}')
    print(f'Testing with "100":')
    try:
        print(f'{input_temperature("100")}')
    except Exception as err:
        print(f'For "100" caught: {err}')
    print(f'Testing with "-50":')
    try:
        print(f'{input_temperature("-50")}')
    except Exception as error:
        print(f'For "-50" caught: {error}')
    print(f'Testing with "abc":')
    try :
        input_temperature("abc")
    except Exception as err:
        print(f'For "abc" caught: {err}')

def test_error_types() -> None:
    for i in range(0,5):
        print(f"Testing garden_operations({i})")
        try:
            garden_operations(i)
        except Exception as err:
            print(f"Caught: {err}")

if __name__ == "__main__":
    print("=== STARTING TESTS         ")
    test_temperature()
    print("=== STARTING ERROR TEST")
    test_error_types()
    print("=== All test completed.   ")
