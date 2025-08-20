class Calculator:
    def __init__(self):
        self.result = 0
        
    def add(self, number):
        self.result += number
        return self.result
    
    def subtract(self, number):
        self.result -= number
        return self.result
    
    def multiply(self, number):
        self.result *= number
        return self.result
    
    def divide(self, number):
        if number == 0:
            print("Error: Division by zero")
            return self.result
        self.result /= number
        return self.result
    
    def clear(self):
        self.result = 0
        return self.result
    
    def get_result(self):
        return self.result  
    

calc = Calculator()

print("\nSimple Calculator\n")
print("Commands: add, sub, mul, div, clear, result, exit")

while True:
    command = input("\nEnter command: ").lower()
    
    if command == "exit":
        print("Exiting...")
        break
    
    elif command in ["add", "sub", "mul", "div"]:
        num = float(input("Enter number: "))
        
        if command == "add":
            calc.add(num)
        elif command == "sub":
            calc.subtract(num)
        elif command == "mul":
            calc.multiply(num)
        elif command == "div":
            calc.divide(num)
        
        print("Result:", calc.get_result())
    
    elif command == "clear":
        calc.clear()
        print("Result cleared. Current result:", calc.get_result())
    
    elif command == "result":
        print("Current result:", calc.get_result())
    
    else:
        print('Invalid command. Try again.')