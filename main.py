"""
Assignment 1 & Activity 2 — Beginner-Friendly Demo

WHAT'S INSIDE:
- Character (parent class) with attributes & methods
- Superhero (child class) that inherits from Character and overrides introduce()
- Encapsulation example: 'energy' is controlled via a property (0..100)
- Vehicles (Vehicle, Car, Plane, Boat) all implement move() differently (polymorphism)
"""

# ---------- Assignment 1: Your Own Class (with inheritance & encapsulation) ----------

class Character:
    def __init__(self, name, age):
        # Attributes (facts about the object)
        self.name = name
        self.age = age

        # "Protected" by convention (single underscore): treat as internal
        self._energy = 100  # start full

    # Encapsulation: property ensures energy stays between 0 and 100
    @property
    def energy(self):
        return self._energy

    @energy.setter
    def energy(self, value):
        if value < 0:
            self._energy = 0
        elif value > 100:
            self._energy = 100
        else:
            self._energy = value

    def introduce(self):
        print(f"Hi, I'm {self.name}, I'm {self.age} years old. Energy: {self.energy}")

    def rest(self):
        # Increase energy safely using the setter above
        self.energy = self.energy + 10
        print(f"{self.name} rests. Energy is now {self.energy}.")


# Child class that INHERITS from Character
class Superhero(Character):
    def __init__(self, name, age, power, alias):
        # Call the parent constructor to set name, age, energy
        super().__init__(name, age)
        self.power = power
        self.alias = alias

    def use_power(self):
        # Using a power costs energy
        if self.energy >= 20:
            print(f"{self.alias} uses {self.power}! 💥")
            self.energy = self.energy - 20
        else:
            print(f"{self.alias} is too tired to use {self.power}. (Energy: {self.energy})")

    # POLYMORPHISM via method overriding: different introduce()
    def introduce(self):
        print(
            f"I am {self.alias} (real name: {self.name}), age {self.age}. "
            f"My power is {self.power}. Energy: {self.energy}"
        )


# ---------- Activity 2: Polymorphism Challenge (same method name, different behavior) ----------

class Vehicle:
    def move(self):
        print("This vehicle moves somehow.")

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")


# ---------- Demo / Test Code (safe to leave in your submission) ----------

def main():
    print("=== Assignment 1: Superheroes ===")
    hero1 = Superhero("Clark Kent", 30, "Super Strength", "Superman")
    hero2 = Superhero("Bruce Wayne", 35, "High Intelligence", "Batman")

    hero1.introduce()
    hero1.use_power()
    hero1.use_power()
    hero1.rest()
    hero1.introduce()

    print()

    hero2.introduce()
    hero2.use_power()
    hero2.use_power()
    hero2.rest()
    hero2.introduce()

    print("\n=== Activity 2: Vehicles (Polymorphism) ===")
    vehicles = [Car(), Plane(), Boat()]
    for v in vehicles:
        v.move()


# This lets the file run when you press "Run", but not auto-run if it's imported elsewhere
if __name__ == "__main__":
    main()
