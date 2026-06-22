array = [3, 8, 12, 5, 7, 14]

def linearSearch(array, target):

    for i in range(len(array)):

        if array[i] == target:
            return i

    return -1

print(linearSearch(array, 5))