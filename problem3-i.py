# i) To read a matrix of size m*n from the 
# keyboard and display the same on the screen 
# using the function. 
def read_matrix(m,n):
    matrix = []
    print("Enter the elements row wise: ")
    for i in range(m):
        row = []
        for j in range(n):
            row.append(int(input()))
        matrix.append(row)
    return matrix

def display_matrix(matrix):
    for row in matrix:
        for element in row:
            print(element, end=' ')
        print()

# Main program
m = int(input("Enter number of rows: "))
n = int(input("Enter number of columns: "))
matrix = read_matrix(m, n)
print("\nThe matrix is:")
display_matrix(matrix)