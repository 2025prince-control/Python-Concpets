
class car:
    def __init__(self, brand,price):
     self.__brand = brand
     self.__price = price
    def display(self):
        print(self.__brand, self.__price)


class bike(car):
    def __init__(self, brand, price, name):
        super().__init__(brand, price)
        self.name = name

    def display(self):
        
       print(self.brand, self.price, self.name)   

c1=car("Audi",100000)
c1.display()
b1 = bike("BMW",50000,"R15")
b1.display()
 
