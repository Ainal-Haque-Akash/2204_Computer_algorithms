# Given an array of integers, you are allowed to perform at most one swap between any two elements before computing the result.
# After the optional swap, calculate the sum of the maximum element of every prefix subarray (from index 0 to i for all i).
# The objective is to determine the maximum possible sum achievable.

def prefix_max_sum(arr):
    total = 0
    current_max = arr[0]
    
    for num in arr:
        current_max = max(current_max, num)
        total += current_max
    
    return total


# Take input
n = int(input("Enter number of elements: "))
arr = list(map(int, input("Enter elements separated by space: ").split()))

# Original sum
original_sum = prefix_max_sum(arr)

# Find index of maximum element
max_index = arr.index(max(arr))

# Swap max element with first element
arr[0], arr[max_index] = arr[max_index], arr[0]

# Sum after swap
swapped_sum = prefix_max_sum(arr)

# Print maximum possible sum
print("Maximum possible sum:", max(original_sum, swapped_sum))