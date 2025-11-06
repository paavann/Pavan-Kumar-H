class Calculator:
    def __init__(self, a: float, b: float, operation: str):
        self.a = a
        self.b = b
        self.operation = operation.lower()


    def calculate(self) -> float:
        if self.operation == "add":
            return self.a + self.b
        elif self.operation == "sub":
            return self.a - self.b
        elif self.operation == "mul":
            return self.a * self.b
        elif self.operation == "div":
            if self.b == 0:
                raise ValueError("cannot divide by zero.")
            return self.a / self.b
        else:
            raise ValueError("invalid operation type. choose from: add, sub, mul, div.")
        

def get_float(prompt: str) -> float:
    while True:
        value = input(prompt)
        try:
            return float(value)
        except ValueError:
            print("invalid input! please enter a numeric value.")

if __name__ == "__main__":
    a = get_float("enter first number (a): ")
    b = get_float("enter second number (b): ")
    operation = input("enter operation (add, sub, mul, div): ")

    try:
        calc = Calculator(a, b, operation)
        result = calc.calculate()
        print(f"result: {result:.2f}")
    except ValueError as e:
        print(f"error: {e}")