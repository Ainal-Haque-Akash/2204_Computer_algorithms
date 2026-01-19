#To Display n number of natural numbers and their sum.
n = int(input("Enter a positive integer: :"))
sum = 0
for i in range(1, n + 1):
    print(i, end=' ')
    sum += i

print("\n the sum of first ",n,"natural number is :",sum)