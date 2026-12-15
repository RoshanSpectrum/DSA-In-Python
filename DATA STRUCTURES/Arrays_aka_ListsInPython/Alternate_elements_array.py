def getAlternates(arr):
    result = []

    for i in range(0, len(arr), 2):
        result.append(arr[i])
    return result

if __name__ == "__main__":
    arr = [10, 20, 30, 40, 60]
    result = getAlternates(arr)
    print(result) #output -> [10, 30, 60]
    print(" ".join(map(str, result))) # for passing automated test cases on coding platforms -> where the output is graded by strict character text matching -> 10 30 60

