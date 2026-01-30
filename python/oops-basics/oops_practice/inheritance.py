# Inheritance: A mechanism where a new class (child or derived class) acquires properties and behaviour from an existing class(parent class)

# Child class gets features from parent class and can add it's own, can override also.

class Animal:
    def __init__(self,name):
        self.name = name
    
    def speak(self):
        raise NotImplementedError("Subclass will have to implement it")

class Dog(Animal):
    def __init__(self,name, bread):
        super().__init__(name)
        self.bread = bread
    
    def speak(self):
        return f"{self.name} speaks woof!"
    
class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"
    
class FlyingMixin:
    def __init__(self):
        return "I can fly."
    

class Bird(Animal, FlyingMixin):
    def speak(self):
        return f"{self.name} says Chrip"
    

c1 = Cat("catty")
print(c1.speak())
print(c1.name)
b1 = Bird("eagle")
print(b1.speak())

    