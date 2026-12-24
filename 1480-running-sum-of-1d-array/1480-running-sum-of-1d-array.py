class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        x =0
        list = []
        for i in nums:
            x =x+i
            list.append(x)
        return list    
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna