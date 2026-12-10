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

class Flower(Plant):
    
    def __init__(self, name, height, age, behavior, color_attibute):
        super().__init__(name, height, age, behavior)
        self._color_attibute = color_attibute
        self._blooming = False

    def bloom(self):
        self._blooming = True

    def show(self):
        print(f"{super().show()}, color: {self._color_attibute}")
        x = "is blooming beautifully" if self._blooming else "has not bloomed yet"
        print(f"{self._name} {x}")

class Tree(Plant):

    def __init__(self, name, height, age, behavior, trunk_diameter):
        super().__init__(name, height, age, behavior)
        self._trunk_diameter = trunk_diameter
   
    def produce_shade(self):
        print(f"The {self._name} now produces a shade of {self._height}cm long and {self._trunk_diameter}cm wide.")

    def show(self):
        print(f"{super().show()}, trunk diameter : {self._trunk_diameter}")

class Vegetable(Plant):

    def __init__(self, name, height, age, behavior, harvest_season, nutritional_value):
        super().__init__(name, height, age, behavior)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def show(self):
        print(f"{super().show()}, harvest season: {self._harvest_season} and nutritional value: {self._nutritional_value}")

    def grow(self):
        super().grow()
        self._nutritional_value += 1

    def age(self):
        super().age()
        self._nutritional_value += 1

if __name__ == "__main__":
    veg = Vegetable("Carrot", 15, 89, 0.2, "April", 16)
    flo = Flower("Rose", 8, 16, 0.2, "White")
    tr = Tree("Accacia", 250, 1500, 0.01, 30)

    veg.show()
    veg.age()
    veg.show()
    veg.grow()
    veg.show()
    flo.show()
    flo.bloom()
    flo.show()
    tr.show()
    tr.produce_shade()
