class Solution:
    def isHappy(self, n: int) -> bool:
        oldres = set()
        num = str(n)

        while num not in oldres:
            oldres.add(num)
            total = 0
            for digit in num:
                dig = int(digit)
                total = total +(dig*dig)
            if total == 1:
               return True       
            num = str(total)
        
        return False 