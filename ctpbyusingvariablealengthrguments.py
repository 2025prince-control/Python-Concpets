class calculator:
    def add(self, *args):
            return sum(args)
    
calc = calculator()
print(calc.add(5))
print(calc.add(5, 10))
print(calc.add(5, 10, 15))
print(calc.add(5, 10, 15, 20))          



    