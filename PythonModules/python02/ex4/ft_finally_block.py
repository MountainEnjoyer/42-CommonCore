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


def water_plant(plant_name: str) -> None:
    if plant_name == plant_name.capitalize():
        print(f"{plant_name} has been watered")
    else:
        raise PlantError(f"Failed during watering process of {plant_name}")


def test_watering_system(plants: list[str]) -> None:
    print("Opening the watering system")
    try:
        for i in plants:
            water_plant(i)
    except GardenError as err:
        print(f"Caught: {err}")
        return
    finally:
        print("Closing the watering system")


if __name__ == "__main__":
    print("=== TESTING WATER SYSTEM")
    test_watering_system(["Tomato", "Lettuce", "Carrrot"])
    test_watering_system(["Tomato", "Lettuce", "caRrrot"])
    print("=== All test completed.   ")
