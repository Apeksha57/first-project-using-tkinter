# Parent class
class Animal:
    def __init__(self, name, age, gender):
        self.name = name        # kept for readable prints
        self.age = age          # UML: age
        self.gender = gender    # UML: gender

    def isMammal(self):
        """Default: most animals are not assumed mammal unless subclass overrides."""
        return False

    def mate(self, other):
        """
        Simple mating rule:
          - must be same species (same class)
          - must be opposite gender
        """
        if type(self) is not type(other):
            print(f"{self.name} cannot mate with {other.name}: different species.")
            return False

        print(f"{self.name} and {other.name} of species {self.__class__.__name__} are mating.")
        return True

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")


# Child classes
class Duck(Animal):
    def __init__(self, name, age, gender, beakColor):
        super().__init__(name, age, gender)
        self.beakColor = beakColor  # UML: beakColor

    def swim(self):
        print(f"{self.name} is swimming in a pond.")

    def quack(self):
        print(f"{self.name} says Quack!")


class Fish(Animal):
    def __init__(self, name, age, gender, sizeInFeet):
        super().__init__(name, age, gender)
        self.sizeInFeet = sizeInFeet  # UML: sizeInFeet

    def swim(self):
        print(f"{self.name} is swimming in a river.")

    def canEat(self, food=None):
        if food:
            print(f"{self.name} the fish can eat {food}.")
        else:
            print(f"{self.name} the fish can eat typical fish food.")


class Zebra(Animal):
    def __init__(self, name, age, gender, is_wild=True):
        super().__init__(name, age, gender)
        self.is_wild = is_wild  # UML: is_wild

    def isMammal(self):
        # Zebras are mammals
        return True

    def run(self):
        habitat = "the wild" if self.is_wild else "the grassland"
        print(f"{self.name} is running in {habitat}.")


# Testing
donald = Duck("Donald", age=3, gender="male", beakColor="yellow")
daisy  = Duck("Daisy",  age=2, gender="female", beakColor="orange")
nemo   = Fish("Nemo",   age=1, gender="male", sizeInFeet=0.5)
marty  = Zebra("Marty", age=5, gender="male", is_wild=True)

# Duck behavior
donald.swim()
donald.quack()

# Fish behavior
nemo.swim()
nemo.canEat("algae")

# Zebra behavior
marty.run()
print(f"Is {marty.name} a mammal? {marty.isMammal()}")

# Mating examples
donald.mate(daisy)    # should succeed (same species)
donald.mate(marty)    # should fail (different species)