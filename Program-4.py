class Multiples():
    def __init__(self, a: list[int]):
        self.a = a
        self.divisor: list[int] = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    def get_multiples(self) -> dict[int, int]:
        multiple_count: dict[int, int] = {}
        for i in self.divisor:
            count: int = 0
            for j in self.a:
                if j%i == 0:
                    count = count + 1
            
            multiple_count[i] = count
        return multiple_count
    


if __name__ == "__main__":
    a = input("enter the list of numbers seperated by commas to find the multiples: ")

    try:
        a = [int(num.strip()) for num in a.split(",")]
        mul = Multiples(a)
        result = mul.get_multiples()

        print("multiples count for each divisor: ", result)
    except ValueError:
        print("error: please enter only integers separated by commas")