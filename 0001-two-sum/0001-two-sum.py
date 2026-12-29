class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        ans: dict[int, int] = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in ans:
                return [ans[complement], i]
            ans[num] = i
        return []