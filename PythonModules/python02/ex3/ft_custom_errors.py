class GardenError(Exception):
    def __init__(self, message: str = "Unknown GardenError") -> None:
        super().__init__(message)
        self.message = message

    def __str__(self) -> str:
        return f'GardenError: {self.message}'


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown PlantError") -> None:
        super().__init__(message)
        self.message = message

    def __str__(self) -> str:
        return f'PlantError: {self.message}'


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown WaterError") -> None:
        super().__init__(message)
        self.message = message

    def __str__(self) -> str:
        return f'WaterError: {self.message}'


def test_custom_error(i: int) -> None:
    if i == 0:
        try:
            raise GardenError("test")
        except GardenError as err:
            print(f"Caught: {err}")
    elif i == 1:
        try:
            raise PlantError("test")
        except PlantError as err:
            print(f"Caught: {err}")
    elif i == 2:
        try:
            raise WaterError("test")
        except WaterError as err:
            print(f"Caught: {err}")
    else:
        for error in (PlantError("test"), WaterError("test")):
            try:
                raise error
            except GardenError as err:
                print(f"Caught by GardenError: {err}")


if __name__ == "__main__":
    print("=== STARTING CUSTOM ERROR TEST")
    for i in (0, 1, 2, 3):
        test_custom_error(i)
    print("=== All test completed.   ")
