class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def meow(self):
        return f"Мяу! Меня зовут {self.name}"

    def happy_birthday(self):
        self.age += 1
        return f"{self.name} празднует день рождения — ему {self.age}!"
