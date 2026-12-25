def input_temperature(temp_str: str) -> None:
    temp = int(temp_str)
    return temp

def test_temperature() -> None:
    print(f'Testing with "25":')
    print(f'{input_temperature("25")}')
    print(f'Testing with "abc":')
    try :
        input_temperature("abc")
    except ValueError:
        print("Temperature is not a number.")    

if __name__ == "__main__":
    test_temperature()
    print("All test completed.")
