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
        print(f"{self.name}: {self.height:.1f}cm, {self.ages} days old")

if __name__ == "__main__":
    plant1 = Plant("Rose", 42, 15, 0.1)
    print("==== Garden Plant Growth ====")
    plant1.show()
    for i in range(1, 8):
        print(f"==== Day {i} ====")
        plant1.age()
        plant1.grow()
        plant1.show()
    plant1.growth()

