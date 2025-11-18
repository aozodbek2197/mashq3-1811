class Animal:
    def speak(self):
        return "Some sound"


class Dog(Animal):
    def speak(self):
        return "Woof"


class Cat(Animal):
    def speak(self):
        return "Meow"


class Cow(Animal):
    def speak(self):
        return "Moo"

animals = [
    Dog(),
    Cat(),
    Cow(),
    Dog(),
    Cat()
]

for a in animals:
    print(a.speak())
