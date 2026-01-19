#Problem 4: You are given an integer followed by integers. Your task is to find the maximum and minimum element in the array.
n = int(input("Enter the number of elements: "))
arr =[]
print(f"Enter {n} elements: ")
for i in range(n):
    element = int(input())
    arr.append(element)
    max_element = max(arr)
    min_element = min(arr)
print("Maximum element is:", max_element)
print("Minimum element is:", min_element)