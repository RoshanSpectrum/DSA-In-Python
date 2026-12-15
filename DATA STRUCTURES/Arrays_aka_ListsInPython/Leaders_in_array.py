''' Given an array arr[] of size n, the task is to find all the Leaders in the array. An element is a Leader if it is greater than or equal to all the elements to its right side.

Note: The rightmost element is always a leader.

Eg,.
Input: arr[] = [16, 17, 4, 3, 5, 2]
Output: [17 5 2]
Explanation: 17 is greater than all the elements to its right i.e., [4, 3, 5, 2], therefore 17 is a leader. 5 is greater than all the elements to its right i.e., [2], therefore 5 is a leader. 2 has no element to its right, therefore 2 is a leader. '''

#1 Naive Approach - Double Loops -> O(n^2) TC

""" ef leaders(arr):
    res = []
    l = len(arr)

    for i in range(l):
        for j in range(i+1, l): #traverse ele to right
            if(arr[i] < arr[j]):
                break
        else:
            res.append(arr[i])
    return res

if __name__ == "__main__":
    arr = [15, 21, 23, 3, 7, 1]
    res = leaders(arr)
    print(res)
    print(" ".join(map(str, res))) 
"""
#2 Suffix Maximum - O(n) TC

''' idea -> trasverse all elements from right to left -> keep track of maximum ele till now. '''

def leaders(arr):
    res = []
    l = len(arr)

    maxRight = arr[-1] # rigth most ele
    res.append(maxRight) # right most ele -> always a leader

    for i in range(l - 2, -1, -1):
        if arr[i] >= maxRight:
            maxRight = arr[i]
            res.append(maxRight)
# Restore left-to-right order
    res.reverse()
    
    return res 

if __name__ == "__main__":
    arr = [15, 21, 23, 3, 7, 1]
    res = leaders(arr)
    print(res)
    print(" ".join(map(str, res)))
