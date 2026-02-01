# An array will be given, along with a target value and the number of additions allowed.
#  By adding all the elements of the array and/or adding extra numbers,
#  the total must become equal to the target value. If it is possible,
#  print YES; otherwise, print NO.
def can_reach_target(arr, target, additions_allowed):
    current_sum = sum(arr)
    difference = target - current_sum
    if difference <= 0:
        return "YES"
    if difference <= additions_allowed:
        return "YES"
    return "NO"
#taking input from user
array_input = input("enter the elements of your choice: ").split()
array = [int(x) for x in array_input]
target_value = int(input("enter the target value: "))
additions_allowed = int(input("enter the number of additions allowed: "))
result = can_reach_target(array, target_value, additions_allowed)
print(result)