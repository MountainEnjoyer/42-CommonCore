class Plant:

    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")

if __name__ == "__main__":
    plant1 = Plant("Rose", "42", "15")
    plant2 =  Plant("Monstera", "12", "55")
    plant3 = Plant("Ivy", "52", "8")
    plant1.show()
    plant2.show()
    plant3.show()
