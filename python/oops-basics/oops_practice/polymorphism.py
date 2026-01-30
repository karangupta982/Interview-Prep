# Polymorphism: Ability of different objects to respond to the same method call in difference ways.


class Dog:
    def speak(self):
        return "woof"
    
class Cat:
    def speak(self):
        return "Meow!"
    
class Duck:
    def speak(self):
        return"Quack!"


cat = Cat()
dog = Dog()
duck = Duck()

print(cat.speak())
print(dog.speak())
print(duck.speak())

print()

# -------------------


class Shape:
    def area(self):
        pass

class Rectangle:
    def __init__(self,width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return (self.height*self.width)
    
class Circle:
    def __init__(self,radius):
        self.radius = radius

    def area(self):
        return 3.14*self.radius*self.radius
    

shapes = [Rectangle(2,4), Circle(5)]

for shape in shapes:
    print(shape.area())
    

print()


# -----------------

def process_payment(payment_method):
    payment_method.pay()


class CreditCard:
    def __init__(self):
        print("Initiating payment with your credit card")

    def pay(self):
        print("Payment processing with your credit card")

    def __del__(self):
        print("payment succeeded with your credit card")

class Paypal:

    def __init__(self):
        print("payment initiating with paypal")

    def pay(self):
        print("payment processing with paypal")

    def __del__(self):
        print("payment succeeded with you paypal")

process_payment(Paypal())
process_payment(CreditCard())





        