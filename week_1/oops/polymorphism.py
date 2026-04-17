class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Generic animal sound"

class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"

# Creating instances of different animal types
buddy = Dog("Buddy")
whiskers = Cat("Whiskers")
generic_animal = Animal("Creature")

# Storing them in a list
animals = [buddy, whiskers, generic_animal]

# Iterating through the list and calling the 'speak' method
# Notice how the correct 'speak' method is called for each object
for animal in animals:
    print(f"{animal.name} says: {animal.speak()}")