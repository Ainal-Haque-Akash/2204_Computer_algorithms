# Problem 2: ii) To print the Floyd’s Triangle till n number of user input: 
# 1 
# 01 
# 101
# 0101 
# 10101
n = int(input("Enter a positive integer: "))
num =1
for i in range(1, n+1):
    for j in range(i):
        print(num, end=' ')
        if num==1:
            num=0
        else:
            num =1
    print()