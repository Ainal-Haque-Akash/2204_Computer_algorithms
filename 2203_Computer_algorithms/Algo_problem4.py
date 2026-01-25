# Take an array as input from the user. Then take another input as a target value.
# Add any two numbers from the array and check whether their sum is equal to the target value.
# If it is equal, print ‘It’s a match’; otherwise, print ‘There is no possible match after the addition.
def check_sum_match(arr, target):
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] + arr[j] == target:
                print(f"the matching elements are: {arr[i]} and {arr[j]}")
                return "it's a match"
    return "there is no possible match after the addition"
#taking input from user
array_input = input("enter the elements of your choice: ").split()
array = [int(x) for x in array_input]
target_value = int(input("enter the target value: "))
result = check_sum_match(array, target_value)
print(result)