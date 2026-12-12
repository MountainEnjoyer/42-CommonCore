class Plant:

    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    plant1 = Plant("Rose", 42, 15)
    plant2 = Plant("Monstera", 12, 55)
    plant3 = Plant("Ivy", 52, 8)

    print("=== Garden Plant Registry ===")
    plant1.show()
    plant2.show()
    plant3.show()
