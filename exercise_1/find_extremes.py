A = [4, 2, 7, 1, 5, 9]

max_value = A[0]
min_value = A[0]

for num in A:
    
    if num > max_value:
        max_value = num
    
    if num < min_value:
        min_value = num

print("List:   ", A)
print("Maximum:", max_value)
print("Minimum:", min_value)