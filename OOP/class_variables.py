"""
Basic Python OOP for Beginners:
- Creating classes
- Instance variables and methods
- Simple inheritance and method overriding
- Basic class variables
"""

# Base class
class Animal:
    kingdom = "Animalia"  # Class variable shared by all animals

    def __init__(self, name, species):
        self.name = name        # Instance variable for name
        self.species = species  # Instance variable for species

    def make_sound(self):
        print(self.name + " makes a sound.")

    def info(self):
        print(self.name + " is a " + self.species + " and belongs to the kingdom " + Animal.kingdom + ".")

# Child class inheriting from Animal
class Dog(Animal):
    species_type = "Canis familiaris"  # Class variable specific to Dog

    def __init__(self, name, breed):
        self.name = name
        self.species = "Dog"   # Fixed species for Dog
        self.breed = breed     # Instance variable unique to Dog

    def make_sound(self):
        print(self.name + " says Woof!")

    def dog_info(self):
        print(self.name + " is a " + self.breed + " of species " + Dog.species_type + ".")

# Child class inheriting from Animal
class Cat(Animal):
    species_type = "Felis catus"  # Class variable specific to Cat

    def __init__(self, name, color):
        self.name = name
        self.species = "Cat"   # Fixed species for Cat
        self.color = color     # Instance variable unique to Cat

    def make_sound(self):
        print(self.name + " says Meow!")

    def cat_info(self):
        print(self.name + " is a " + self.color + " cat of species " + Cat.species_type + ".")

def main():
    animal = Animal("Generic Animal", "Unknown")
    animal.info()
    animal.make_sound()
    print("Access class variable kingdom from instance: " + animal.kingdom)
    print("Access class variable kingdom from class: " + Animal.kingdom)
    print()

    dog = Dog("Buddy", "Golden Retriever")
    dog.info()
    dog.make_sound()
    dog.dog_info()
    print("Dog kingdom (class variable): " + Dog.kingdom)
    print("Dog species_type (class variable): " + Dog.species_type)
    print()

    cat = Cat("Whiskers", "Black")
    cat.info()
    cat.make_sound()
    cat.cat_info()
    print("Cat kingdom (class variable): " + Cat.kingdom)
    print("Cat species_type (class variable): " + Cat.species_type)
    print()

    # Change class variable kingdom for all animals
    print("Changing Animal.kingdom to 'New Kingdom'")
    Animal.kingdom = "New Kingdom"

    animal.info()
    dog.info()
    cat.info()

if __name__ == "__main__":
    main()