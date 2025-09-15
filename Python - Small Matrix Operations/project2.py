import random
# --------------------------------------- Privious Project ----------------------------------------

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


def check_for_abs_zero(x):
    return 0 if x == 0 else x


# print one row of a matrix in a beautiful way
def print_row(row, end='\n'): 
    # makes a list of strings using entries in the row and formating them
    # then joins the created list by a white space and prints it
    print(f"|{' '.join([f'{check_for_abs_zero(round(x, 3)):< 8.3g}' for x in row])}|", end=end)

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

# --------------------------------------- Second Project ----------------------------------------

# I created a matrix class
class Matrix():
    def __init__(self, matrix):
        self.matrix = matrix[:]       # the actual 2d array of matrix
        self.rows = mat_h(self.matrix)# number of rows
        self.cols = mat_w(self.matrix)# number of columbs

    # multipication of two matrix
    def __mul__(self, other):
        return Matrix(multiply(self.matrix, other.matrix))
    
    # prints the matrix in a beautiful
    def print(self):
        for row in self.matrix: 
            print_row(row)
        print() # prints a new line at the end
    
    # swap two rows of the matrix
    def swap_rows(self, first, second):
        temp = self.matrix[first]
        self.matrix[first] = self.matrix[second]
        self.matrix[second] = temp

    # and the product of a row to another row
    def add_row(self, from_row, to_row, multiplier = 1):
        self.matrix[to_row] = [(x * multiplier)+y for x,y in zip(self.matrix[from_row], self.matrix[to_row])]

    # multiplays an entire row with an amount
    def multiply_row(self, row_index, amount):
        self.matrix[row_index] = [x * amount for x in self.matrix[row_index]]
    
    def Tilda(self, i, j):
        newMat = []
        for r in range(self.rows):
            newRow = []
            for c in range(self.cols):
                if(r != i and c != j): # add every element if it's not in i row and j column
                    newRow.append(self.matrix[r][c]) 
            if newRow != []:           # don't add and empty row
                newMat.append(newRow)
        return Matrix(newMat)

    def RREF(self, printSteps = False):
        newMat = Matrix(self.matrix)
        for i in range(newMat.rows):                    # for each row in the matrix
            for j in range(i, newMat.rows):             # first we search for an element in column i that isn't zero
                if(newMat.matrix[j][i] != 0):
                    newMat.swap_rows(i, j)              # if we found one, we swap its row with "i"th row
                    break                               # and we end the search

            if(newMat.matrix[i][i]) == 0:               # if we didn't found anything other then zero, we move on
                continue
            newMat.multiply_row(i, 1/newMat.matrix[i][i]) # we make "Yek pishro"
            if(printSteps):
                newMat.print()
            for j in range(newMat.rows):                  
                if(i == j):
                    continue
                newMat.add_row(i, j, -newMat.matrix[j][i]) # and we make other element in "i"th column zero
            
            if(printSteps):
                newMat.print()
        return newMat

# Generates a ixj marix with each member ranges between -99 to 99
def Generate_Random_Matrix(i, j): 
    mat = []
    for x in range(i):
        row = []
        for t in range(j):
            row.append(random.randint(-99,99))
        mat.append(row)
    return Matrix(mat)

def Determinant(mat:Matrix):
    if mat.cols == mat.rows == 1:
        return mat.matrix[0][0] # if matrix is 1x1 then its determinant it's itself (recursive end)
    ans = 0

    # Laplas formila by using Tilda function in a recursive function
    for j in range(mat.cols):
        c = pow(-1, 0 + j) * Determinant(mat.Tilda(0,j)) # Generate c(1j)
        ans += mat.matrix[0][j] * c                      # add a(1j) * c(1j) to ans
    return ans


# I made everything in class format exapt Dererminant 
# But here is the function format if you want it
def Tilda(mat, i, j):
    return Matrix(mat).Tilda(i,j)

def RREF(mat):
    return Matrix(mat).RREF()

# A random matrix
A = Generate_Random_Matrix(5,5)
print("Matrix A:")
A.print()

# A random tilda
t1 = random.randint(0, A.rows - 1)
t2 = random.randint(0, A.cols - 1)
print(f"Tilda A({t1},{t2}):")
A.Tilda(t1,t2).print()

print(f"Determinant of A: {Determinant(A)}")

B = Generate_Random_Matrix(6,7)
print("Matrix B:")
B.print()
print("RREF B:")
B.RREF().print()

