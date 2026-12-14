class Solution:
    def replaceDigits(self, s: str) -> str:
        chars = list(s)
        for i in range(1, len(chars), 2):
            chars[i] = chr(ord(chars[i-1]) + int(chars[i]))
        return "".join(chars)

def main():
    s = "a1c1e1"
    sol = Solution()
    print(sol.replaceDigits(s))

if __name__ == "__main__":
    main()