''' Find the number on the opposite face for a given number n in range 1-6.
1. Naive Approach -> if-else Statement - O(1) Time and O(1) Space '''

def oppFaceOfDice(n):
    if n == 1:
        return 6
    elif n == 2:
        return 5
    elif n == 3:
        return 4
    elif n == 4:
        return 3
    elif n == 5:
        return 2
    else:
        return 1

if __name__ == "__main__": 
    n = 2
    print(oppFaceOfDice(n))

''' Better Approach -> Sum of Two Sides - O(1) Time and O(1) Space
Based on the observation that the sum of two opposite sides of a cubical dice is equal to 7.'''

def oppositeFaceOfDice(n):
    ans = 7 - n
    return ans

n = 2
print(oppositeFaceOfDice(n))