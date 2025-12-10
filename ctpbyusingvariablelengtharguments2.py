class Calci:
    def add(self, *args):
        return sum(args)

    def multiply(self, *args):
        result = 1
        for n in args:
            result *= n
        return result

    def subtract(self, *args):
        result = args[0]
        for n in args[1:]:
            result -= n
        return result

    def divide(self, *args):
        result = args[0]
        for n in args[1:]:
            result /= n
        return result

cl = Calci()
operator = input("Enter operator (+, -, *, /): ")
user_input = input("Enter numbers separated by commas: ")

nums = tuple(map(int, user_input.split(",")))

if operator == '+':
    print("Result:", cl.add(*nums))

elif operator == '-':
    print("Result:", cl.subtract(*nums))

elif operator == '*':
    print("Result:", cl.multiply(*nums))

elif operator == '/':
    print("Result:", cl.divide(*nums))

else:
    print("Invalid operator!")

    
