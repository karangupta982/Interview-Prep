# Abstraction: Hiding complex implementation details and showing only essential features to the user.

#  Abstract Class Kya Hai?
# Definition: Abstract class ek aisi class hoti hai jo incomplete hoti hai. Isme kuch methods ka sirf declaration hota hai, implementation nahi. Ye ek blueprint ya contract ki tarah kaam karti hai.
# Key Points:

# Abstract class ko directly instantiate nahi kar sakte (object nahi bana sakte)
# Isko inherit karne wali class ko saare abstract methods implement karne zaroori hai
# Ye ensure karta hai ki sabhi child classes ek consistent structure follow karein

# Kyu use karte hai?

# Taaki sabhi related classes ek common interface follow karein
# Consistency maintain ho - sabke paas same methods ho
# Team work me madad - sabko pata hai kya implement karna hai
# Errors compile time pe hi catch ho jaaye, runtime pe nahi


from abc import ABC, abstractmethod

# ABC (Abstract Base Class) se inherit karna padta hai
class PaymentProcessort(ABC):
 
    # @abstractmethod decorator lagana mandatory h
    @abstractmethod
    def process_payment(self):
        pass  # koi implementation nahi, sirf declaration

    # Ye code kehta hai: "Jo bhi class PaymentProcessor ko inherit karegi, usko process_payment() method implement karna hi padega."
        


from abc import ABC, abstractmethod

# Abstract class: Blue Print
class Vehicle(ABC):

    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass

# Ab agar seedhe Vehicle ka object banana chahoge...
# vehicle = Vehicle()  
# ERROR: TypeError: Can't instantiate abstract class Vehicle
# Kyu error aaya? Kyunki Vehicle incomplete hai - usme methods ka code nahi hai.


class Car(Vehicle):

    def start_engine(self):
        return "Car Engine starting"
    
    def stop_engine(self):
        return "Car enginer stopped"
    

class Bike(Vehicle):
    
    def start_engine(self):
        return "Bike engine started"
    
    def stop_engine(self):
        return "Bike engine stopped"
    

car = Car()
print(car.start_engine())

bike = Bike()
print(bike.start_engine())

# Samjhe kya hua?

# Vehicle ne kaha: "Mere paas start_engine aur stop_engine hone chahiye"
# Car aur Bike ne dono methods implement kar diye
# Ab objects ban sakte hain kyunki sab complete hai


class Truck(Vehicle):
    def start_engine(self):
        return "Truck started"
    
    # stop_engine() implement karna bhool gaye!

# Object banana try karte hain
# truck = Truck()
# ERROR: Can't instantiate abstract class Truck with abstract method stop_engine

# Python rok dega! Ye kehta hai: "Bhai, tumne Vehicle ka contract follow nahi kiya. stop_engine() kaha hai?"



from abc import ABC, abstractmethod

class PaymentProcessor(ABC):

    @abstractmethod
    def process_payment(self,amount):
        pass

class CredictCardProcessor(PaymentProcessor):

    def process_payment(self, amount):
        return f"payment for {amount} successful wit Credit Card"
    

class GooglePayProcessor(PaymentProcessor):

    def process_payment(self,amount):
        return f"payment for {amount} succeesfull with GooglePayProcessor"
    

class UPIProcessor(PaymentProcessor):
    
    def process_payment(self, amount):
        return f"Payment for {amount} successfull wiht UPI Processor"
    
class CryptoProcessor(PaymentProcessor):

    def process_payment(self, amount):
        return F"Processing {amount} via Bitcoin"

def checkout(processor: PaymentProcessor, amount):

    return processor.process_payment(amount)


print(checkout(GooglePayProcessor(), 1000))
print(checkout(CryptoProcessor(), 10000))

# Fayda kya hua?

# Sabka method name same: process_payment()
# Checkout function simple aur clean
# Naya payment method add karna easy - bas PaymentProcessor inherit karo

# ✅ **Abstract class = Incomplete class (blueprint)**  
# ✅ **Isko inherit karne wali class ko abstract methods implement karne ZAROORI hai**  
# ✅ **Direct object nahi bana sakte abstract class ka**  
# ✅ **@abstractmethod decorator lagana mandatory**  
# ✅ **ABC (Abstract Base Class) se inherit karna padta hai**

# -----------

from abc import ABC, abstractmethod

class DatabaseConnection(ABC):

    @abstractmethod
    def connect(self):
        pass

    
    @abstractmethod
    def execute_query(self, query):
        pass

    @abstractmethod
    def stop(self, query):
        pass

class MongoDbConnection(DatabaseConnection):

    def connect(self):
        print("Connecting to mongodb")

    def execute_query(self, query):
        print(f"Executing this ${query}")

    def stop(self):
        print("Stopping mongodb connetion")


class MySQLConnection(DatabaseConnection):

    def connect(self):
        print("Connect with mysql server")

    def execute_query(self, query):
        print("Executing this mysql query")

    def stop(self):
        print("stopping my sql server")


db = MongoDbConnection()
db.connect()

