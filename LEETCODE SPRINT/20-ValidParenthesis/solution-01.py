class Solution:
    def isValid(self, s: str) -> bool:
    #will use python list as a stack
        pairs = {')':'(', ']':'[', '}':'{'}
        stack: list[str] = []

        for ch in s:
            if ch in pairs:
                if not stack or stack.pop() != pairs[ch]:
                    return False
            else:
                stack.append(ch)
        return len(stack) == 0

def main():
    #class instance
    sol = Solution()
    s = "()[]{}"
    print(sol.isValid(s))

if __name__ == "__main__":
    main()



''' s = "()[]{}"
pairs = {')':'(', ']':'[', '}':'{'}
stack: list[str] = []

for ch in s:
    stack.append(ch)

    print(f"{ch} : {pairs.get(ch)}")
print(len(stack))
for ch in s:
    print(stack.pop()) '''