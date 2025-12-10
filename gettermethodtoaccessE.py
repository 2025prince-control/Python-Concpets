class bank:
    def __init__(self, balance):
        self.__balance = balance  # Private member

    def get_balance(self):
     return self.__balance
    
b = bank(1000)
print(b.get_balance()) # Accessing private member via public method
    