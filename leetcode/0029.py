# First attempt: too slow
class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        sign = -1 if ((dividend < 0) != (divisor < 0)) else 1
        dividend, divisor = abs(dividend), abs(divisor)
        quotient = 0
        while dividend >= divisor:
            dividend -= divisor
            quotient += 1

        if sign > 0:
            return max(min(quotient, 2**31 - 1), -2**31)
        else:
            return max(min(-quotient, 2**31 - 1), -2**31)

# Second attempt: violates unwritten restrictions
import math

class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        sign = -1 if ((dividend < 0) != (divisor < 0)) else 1
        dividend, divisor = abs(dividend), abs(divisor)
        quotient = math.e**(math.log(dividend) - math.log(divisor))
        quotient = math.floor(quotient)

        if sign > 0:
            return max(min(quotient, 2**31 - 1), -2**31)
        else:
            return max(min(-quotient, 2**31 - 1), -2**31)

# Third attempt: Success!
class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        # Normalize input
        sign = -1 if ((dividend < 0) != (divisor < 0)) else 1
        dividend, divisor = abs(dividend), abs(divisor)

        # Compute quotient
        div_powers = [[divisor, 1]]
        while div_powers[-1][0] < dividend:
            div_powers.append([
                div_powers[-1][0] + div_powers[-1][0],
                div_powers[-1][1] + div_powers[-1][1],
            ])

        print(div_powers)

        quotient = 0
        for div, prod in div_powers[::-1]:
            if dividend >= div:
                dividend -= div
                quotient += prod

        # Normalize output
        if sign > 0:
            return max(min(quotient, 2**31 - 1), -2**31)
        else:
            return max(min(-quotient, 2**31 - 1), -2**31)

