# Base class
class Animal:
    def __init__(self, name, species):
        self.name = name          # Instance variable for the animal's name
        self.species = species    # Instance variable for species

    def make_sound(self):
        print(f"{self.name} makes a sound.")

    def info(self):
        print(f"{self.name} is a {self.species}.")

# Derived class inheriting from Animal
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, species="Dog")  # Call parent constructor
        self.breed = breed                      # Additional attribute for Dog

    # Override the make_sound method
    def make_sound(self):
        print(f"{self.name} says Woof!")

# Derived class inheriting from Animal
class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name, species="Cat")  # Call parent constructor
        self.color = color                      # Additional attribute for Cat

    # Override the make_sound method
    def make_sound(self):
        print(f"{self.name} says Meow!")

# Test the classes
def main():
    animal = Animal("Generic Animal", "Unknown")
    animal.info()
    animal.make_sound()

    dog = Dog("Buddy", "Golden Retriever")
    dog.info()
    dog.make_sound()

    cat = Cat("Whiskers", "Black")
    cat.info()
    cat.make_sound()

if __name__ == "__main__":
    main()