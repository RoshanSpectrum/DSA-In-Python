class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        for i in range(1, len(nums)):
            nums[i] += nums[i-1]
        return nums

def main():
    nums = [1,1,1,1,1]  #->[1,2,3,4,5]
    sol = Solution()
    print(sol.runningSum(nums))

if __name__ == "__main__":
    main()