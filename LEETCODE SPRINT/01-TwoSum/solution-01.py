class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen: dict[int, int] = {}
        for i, num in enumerate(nums):
            need = target - num
            if need in seen:
                return [seen[need], i]
            seen[num] = i
        return []

''' 1. Instead of checking every pair (i, j) in two loops, walk through nums once.
    2. For each number num at index i, compute its complement need = target - num.
    3. Check if need is already in seen (dict mapping value -> index). If yes, return [seen[need], i]. Otherwise, store seen[num] = i '''