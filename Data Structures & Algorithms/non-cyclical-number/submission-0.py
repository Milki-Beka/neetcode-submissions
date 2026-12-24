class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1 and n not in seen:
            seen.add(n)
            y = 0
            while n > 0:
                x = n % 10
                y += x ** 2
                n //= 10
            n = y
        return n == 1