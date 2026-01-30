# Encapsulation: Bundling data(attributes) and methods that operates on that data together in a single unit(class), while hiding internal implementation details.

# Protects data from unauthorized access and maintains data integrity.

class BankAccount:
    def __init__(self,account_number, balance):
        self.account_number = account_number
        self.__balance = balance
        print("Account has been created")

    def get_balance(self):
        return self.__balance
    
    def deposit(self,amount):
        if amount > 0:
            self.__balance += amount
            print(f"{amount} Money has been deposited")
        else:
            raise ValueError("Invalid amount")
        
    def withdraw(self, amount):
        if amount > 0 and amount<=self.__balance:
            self.__balance -= amount
        else:
            raise ValueError("Invalid amount, amount should be positive and under your available balance")
    
        

account = BankAccount(12,35000)
account.deposit(100000)
print(account.get_balance())



        

    