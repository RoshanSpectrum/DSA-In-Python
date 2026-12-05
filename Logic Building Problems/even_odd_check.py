#1 Naive Approach -> 
#   Finding the Remainder - O(1) Time and O(1) Space

def isEven(n):
    rem = n % 2; 
    if rem == 0:
        return True
    else:
        return False

if __name__ == "__main__":
    n = 15
    if isEven(n):
        print("true")
    else:
        print("false")

#2 Optimized Approach -> Bitwise AND Operator - O(1) Time and O(1) Space

def isEven(n):
    # taking bitwise and of n with 1 
    if (n & 1) == 0: 
        return True
    else:
        return False

if __name__ == "__main__":
    n = 12
    if isEven(n):
        print("true")
    else:
        print("false")