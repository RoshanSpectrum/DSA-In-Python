''' 1. Using Digit Extraction - O(logn) Time and O(1) Space '''

def sumOfDigits(n):
    sum = 0
    while n != 0:

        # last digit
        last = n % 10

        # Add to sum
        sum += last

        # Remove last digit
        n //= 10
    return sum

if __name__ == "__main__":
	n = 12345
	print(sumOfDigits(n))

''' 2. Using Recursion - O(logn) Time and O(logn) Space '''

def sumOfDigits(n):
    # Base Case
    if n == 0:
        return 0
  
    # Recursive Case
    return n % 10 + sumOfDigits(n // 10)

if __name__ == "__main__":
    print(sumOfDigits(12345))

''' 3. Using String Conversion '''

def sumOfDigits(n):
    
    # Convert number to string
    s = str(n)
    sum = 0

    # Loop through each ch, convert to digit, and add to sum
    for ch in s:
        sum += int(ch)

    return sum

n = 12345
print(sumOfDigits(n))


