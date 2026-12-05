''' Reversing Digit by Digit - O(log n) Time and O(1) Space '''

def reverseDigits(n):
    rev = 0

    # Extract digits one by one
    while n > 0:
        # Add the last digit to the reversed number
        rev = rev * 10 + n % 10

        # Remove the last digit from n
        n = n // 10

    return rev


if __name__ == "__main__":
    n = 4562

    print(reverseDigits(n))

''' 2. Built-in function [::-1] - O(log n) Time and O(log n) Space '''

def reverseDigits(n):
    # converting number to string
    s = str(n)

    # reversing the string using slicing methods
    s = s[::-1]

    # converting string back to integer
    n = int(s)

    # returning integer
    return n


if __name__ == "__main__":
    n = 4562
    print(reverseDigits(n))



