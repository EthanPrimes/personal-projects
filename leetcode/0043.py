#
str_to_int = {
    "0": 0,
    "1": 1,
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
}

class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        num1 = num1[::-1]
        num2 = num2[::-1]
        num1 = sum(str_to_int[d] * 10**i for i, d in enumerate(num1))
        num2 = sum(str_to_int[d] * 10**i for i, d in enumerate(num2))

        return str(num1 * num2)
