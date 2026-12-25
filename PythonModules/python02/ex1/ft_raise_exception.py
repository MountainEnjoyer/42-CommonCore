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

if __name__ == "__main__":
    test_temperature()
    print("All test completed.")
