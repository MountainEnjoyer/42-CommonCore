class Plant:
    def __init__(self, name, height: int, age: int, behavior: float):
        self.name = name
        self.height = height
        self.startHeight = height
        self.ages = age
        self.startAge = age
        self.behavior = behavior

    def grow(self):
        self.height = self.height + (self.behavior * (self.ages - self.startAge))

    def age(self):
        self.ages += 1

    def growth(self):
        print(f"Growth so far: {self.height - self.startHeight:.1f}cm")

    def show(self):
        return f"{self.name}: {self.height:.1f}cm, {self.ages} days old"

if __name__ == "__main__":
    plants = {
        Plant("Rose", 42, 92, 0.1),
        Plant("Fern", 12, 17, 0.2),
        Plant("Monstera", 23, 28, 0.1),
        Plant("Alocasia", 9, 10, 0.2),
        Plant("Black Ivy", 78, 48, 0.9),
    }

    print("=== Plant Factory Output ===")
    for plant in plants:
        print(f"Created: {plant.show()}")

