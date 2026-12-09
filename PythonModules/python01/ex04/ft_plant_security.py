class Plant:

    def __init__(self, name, height: int, age: int, behavior: float):
        self._name = name
        self.set_height(height)
        self.set_age(age)
        self._behavior = behavior

    def get_height(self):
        return self._height

    def get_age(self):
        return self._ages

    def set_age(self, age):
        if age <= 0:
            raise ValueError("Age is invalid")
        self._ages = age
        self._start_age= age
   
    def set_height(self, height):
        if height <= 0:
            raise ValueError("Age is invalid")
        self._height = height
        self._start_height = height

    def grow(self):
        self._height = self._height + (self._behavior * (self._ages - self._start_age))

    def age(self):
        self._ages += 1

    def growth(self):
        print(f"Growth so far: {self._height - self._start_height:.1f}cm")

    def show(self):
        return f"{self._name}: {self._height:.1f}cm, {self._ages} days old"

if __name__ == "__main__":
    data = [
        ("Rose", 42, 92, 0.1),
        ("Fern", -1, 17, 0.2),
        ("Monstera", 23, 28, 0.1),
        ]

    for name, height, age, behavior in data:
        try:
            plant = (Plant(name, height, age, behavior))
            print(f"test get_height and get_age: {plant.get_height()}, {plant.get_age()}")
            print(f"Created: {plant.show()}")
            plant.set_height(24)
            plant.set_age(89)
            print(f"Changing the values: {plant.show()}")

        except ValueError as e:
            print(f"Could not create {name}: {e}") 
