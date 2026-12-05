class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        

        count = 0
        count10 = 0
        for i in bills:
            if i == 5:
                count += 1
            elif i // 5 == 2:
                if count <= 0:
                    return False
                count -= 1
                count10 += 1
            elif i // 5 == 4:
                if count10 > 0 and count > 0:
                    count10 -= 1
                    count -= 1
                elif count >= 3:
                    count -= 3
                else:
                    return False
        return True
        