class Odd_Num_Series():
    def __init__(self, a: int):
        self.a = a

    def get_series(self) -> list[int]:
        if self.a<=0:
            return []
        limit = self.a if self.a % 2 != 0 else self.a - 1
        series_num = [num for num in range(1, 2*limit, 2)]
        return series_num


if __name__ == "__main__":
    a = int(input("enter an integer to print series of odd number: "))

    try:
        num = Odd_Num_Series(a)
        result = num.get_series()
        print("series of odd numbers: ", result)
    except ValueError as e:
        print(f"error: {e}")