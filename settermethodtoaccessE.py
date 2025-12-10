class Bank:
    def __init__(self,balance):
         self.__balance = balance  # Private member

    def get_balance(self):
         return self.__balance
        
    def set_balance(self, amount):
         if amount >= 0:
            self.__balance = amount
         else:
            print("Invalid amount.")

b = Bank(1000)
b.set_balance(1500)
print(b.get_balance())  # Accessing updated private member via public method


