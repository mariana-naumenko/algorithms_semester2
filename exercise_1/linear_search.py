arr = [12, 45, 67, 90, 3, 0, 4]
target = 67
def linearSearch(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


print("Index of target :", linearSearch(arr, target)) 