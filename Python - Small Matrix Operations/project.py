def get_mat(): # get a matrix from terminal input
    matrix = []
    row = input()
    # gets input from terminal until it recives an empty line 
    while row != "":
        row = [int(x) for x in row.split()]
        matrix.append(row)
        row = input()
    return matrix

# extra function (I created it for testing)
# create matrix of ones with h rows and w columns (height and width)
def creata_I(h, w): 
    return [[1] * w] * h

# returns number of rows in a matrix (height of a matrix)
def mat_h(A): 
    return len(A)

# returns number of columns in a matrix (width of a matrix)
def mat_w(A): 
    return len(A[0])

# print one row of a matrix in a beautiful way
def print_row(row, end='\n'): 
    # makes a list of strings using entries in the row and formating them
    # then joins the created list by a white space and prints it
    print(f"|{' '.join(['{:< 3d}'.format(x) for x in row])}|", end=end)

# print matrix in a beautiful way
def print_mat(A): 
    if A == False: # multiply function returns False if it couldn't multply
        print("couldn't print your matrix.")
        return
    for row in A: # print each row
        print_row(row)
    print() # prints a new line at the end

# print multipul matrixs in a beutiful sideway way 
def print_some_mat(mat_list): 
    maximum_height = max([mat_h(A) for A in mat_list]) # for the times that matrixes doesn't have the same height
    for x in reversed(range(maximum_height)):
        for mat in mat_list:
            i = mat_h(mat) - x - 1 # if all the matrixes have the same height, i always goes from 0 to max
            if(i >= 0): # if this matrix is shorter than the max matrix height, i is a negative number
                print_row(mat[i], '') # prints a row without a new line
                print("   ", end='') # prints three white space without new line between rows
            else:
                print(" " * (mat_w(mat) * 4 + 4), end="") # create an empty space 
        print() # prints a new line
    print() # prints a new line at the end

# returns -A
def negative_mat(A): 
    return [[-x for x in col] for col in A] # for each x in each column of A make it negative x

def multiply(A, B):
    mA = mat_h(A) # number of rows in A
    nA = mat_w(A) # number of columns in A
    mB = mat_h(B) # number of rows in B
    nB = mat_w(B) # number of columns in B

    if nA != mB: # for multiplication, numbers of columns in A should be equal to numbers of rows in B
        print("Can't multiply")
        return False

    matrix = [] # create an empty matrix
    for i in range(mA):
        row = [] # create an empty row
        for j in range(nB):
            # add an entry to the row by summing products of entries in row i of A and entries in coulmn j of B
            row.append(sum([A[i][k] * B[k][j] for k in range(nA)])) # can also use range(mB)
        matrix.append(row) # add the created row to the matrix
    return matrix

    # a more compact way:
    # return [[sum([A[i][k] * B[k][j] for k in range(nA)]) for j in range(nB)] for i in range(mA)] 

def transpose(A):
    matrix = []
    for i in range(mat_w(A)): # i is index of column
        row = [] # create an empty matrix
        for j in range(mat_h(A)): # j is index of row
            row.append(A[j][i]) # adds column i of A into a row
        matrix.append(row) # adds the created row to the matrix
    return matrix

def isSymmetric(A):
    return A == transpose(A) # if A is equal to transpose of A then A is symmetric

def isSkewSymmetric(A):
    return negative_mat(A) == transpose(A) # if transpose of A is equal to -A then A is skew symmetric

# you can enter your own examples in terminal by typing yes, if you type anything else it uses its own
print('if you want to enter your own matrixes type "yes":')
if input().lower() == "yes":
    print("Enter matrix A:")
    A = get_mat()
    print("Enter matrix B:")
    B = get_mat()
else:
    A = [[1,1,-1],[1,2,0],[-1,0,5]]
    B = [[0,1,-2],[-1,0,3],[2,-3,0]]

print("Your two matrixes:")
print_some_mat((A,B))
print("Product of your matrixes:")
print_mat(multiply(A,B))
print("transposes of your matrixes:")
print_some_mat((transpose(A), transpose(B)))
print(f"matrix A is symmetric: {isSymmetric(A)}")
print(f"matrix A is skew symmetric: {isSkewSymmetric(A)}")
print(f"matrix B is symmetric: {isSymmetric(B)}")
print(f"matrix B is skew symmetric: {isSkewSymmetric(B)}")
# 64543145 markaz moshavere daneshghah