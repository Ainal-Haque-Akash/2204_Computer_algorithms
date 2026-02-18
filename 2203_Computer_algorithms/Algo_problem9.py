# Given a permutation of integers from 1 to n, you are allowed to perform at most one reverse operation on any sroblem ubarray.
# The objective is to obtain the lexicographically maximum possible array after performing at most one reversal.
def lexicographically_max_after_one_reverse(arr):
    n = len(arr)
    
    # Traverse from left
    for i in range(n):
        # Find the maximum element from i to end
        max_val = max(arr[i:])
        
        # If current is already maximum, continue
        if arr[i] == max_val:
            continue
        
        # Find the last occurrence of max_val
        j = n - 1 - arr[::-1].index(max_val)
        
        # Reverse the subarray from i to j
        arr[i:j+1] = reversed(arr[i:j+1])
        
        # Only one reversal allowed
        break
    
    return arr


# Taking input
n = int(input("Enter n: "))
arr = list(map(int, input("Enter permutation: ").split()))

result = lexicographically_max_after_one_reverse(arr)

print("Lexicographically maximum array:", *result)
