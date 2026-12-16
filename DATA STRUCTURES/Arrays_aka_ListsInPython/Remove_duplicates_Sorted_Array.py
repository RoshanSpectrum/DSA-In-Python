from typing import List
def removeDuplicates(arr: List[int]) -> List[int]:
    st = set(arr) #list to sorted set

    #return list(st) # implicit hash sort from 1 to 8 , then out of order 
    return sorted(list(st)) #explicit sort
    #return list(dict.fromkeys(arr))
''' Python Dictionaries preserve insertion order and do not allow duplicate keys '''

'''Loop + Set - DSA Optimized - To get ele in the exact order without using dicts

def removeDuplicates(arr: List[int]) -> List[int]:
    seen = set()
    res = []
    for num in arr:
        if num not in seen:
            seen.add(num)
            res.append(num)
    return res
'''
if __name__ == "__main__":
    arr = [5, 6, 6, 1, 2, 3, 3, 4, 5, 5]
    res = removeDuplicates(arr)
    print(res)

''' Single Traversal - O(n) Time & O(1) Space -  check if the current ele is same as prev ele or not. 

from typing import List


def removeDuplicates(arr: List[int]) -> List[int]:
    n = len(arr)
    if n <= 1:
        return arr

    # Start from the second element
    idx = 1  

    result = []
    result.append(arr[0])

    for i in range(1, n):
        if arr[i]!= arr[i - 1]:
            result.append(arr[i])
    return result


if __name__ == "__main__":
    arr = [1, 2, 2, 3, 4, 4, 4, 5, 5]
    result = removeDuplicates(arr)
    for i in range(len(result)):
        print(result[i], end=' ')
        
'''

