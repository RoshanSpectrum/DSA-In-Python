''' Initialize an empty list to store all subarrays.
Fix the starting index i from 0 to n - 1.
For each i, extend the ending index j from i to n - 1.
For every j, create the subarray from index i to j.
Add the generated subarray to the answer.
Return the list containing all subarrays. '''


def getSubArrays(arr):
    ans = []
    n = len(arr)

    for i in range(n):
        for j in range(i, n):
            subarray = []

            for k in range(i, j + 1):
                subarray.append(arr[k])

            ans.append(subarray)

    return ans


if __name__ == "__main__":
    arr = [1, 2, 3]

    print(getSubArrays(arr))