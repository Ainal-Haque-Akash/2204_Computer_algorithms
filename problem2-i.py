# Problem 2: i) To print the following pattern till n number of user input: 
# 1
# 22
# 333
# 4444 …….

n= int(input("Enter a positive enteger: "))
for i in range(1, n+1):
    for j in range(i):
        print(i, end=' ')
    print()

