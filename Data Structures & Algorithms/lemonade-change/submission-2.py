class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        num5s, num10s = 0, 0

        for bill in bills:
            if bill == 5:
                num5s += 1
            else:
                if num5s == 0:
                    return False
                if bill == 10:
                    num10s += 1
                    num5s -= 1
                else:
                    if num10s > 0:
                        num10s -= 1
                        num5s -= 1
                    elif num5s >= 3:
                        num5s -= 3
                    else:
                        return False

        return True