class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ans = 0
        for n in nums:
            ans^=n
        return ans

def main():
    li = [4, 1, 2, 1, 2]
    sol = Solution()
    print(sol.singleNumber(li))

if __name__ == "__main__":
    main()
