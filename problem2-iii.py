# Problem 2: iii) To print out the following pattern till n number of user input: ***** 
# * 
# ** 
# *** 
# **** 
# *****
n =int (input("Enter a positive integer: "))
for i in range(1, n+1):
    for j in range(i):
        print('*', end='')
    print()