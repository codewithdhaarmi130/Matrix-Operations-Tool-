import numpy as np

print("=== Matrix Operations Tool ===")

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("\nEnter Matrix A")

A = []

for i in range(rows):
    row = list(map(int, input().split()))
    A.append(row)

A = np.array(A)

print("\nEnter Matrix B")

B = []

for i in range(rows):
    row = list(map(int, input().split()))
    B.append(row)

B = np.array(B)

while True:

    print("\n------ MENU ------")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Transpose")
    print("5. Determinant")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        print("\nResult:")
        print(A + B)

    elif choice == 2:
        print("\nResult:")
        print(A - B)

    elif choice == 3:
        print("\nResult:")
        print(np.dot(A, B))

    elif choice == 4:
        print("\nTranspose of Matrix A:")
        print(A.T)

    elif choice == 5:

        if rows == cols:
            print("\nDeterminant:")
            print(np.linalg.det(A))
        else:
            print("Determinant possible only for square matrix")

    elif choice == 6:
        print("Thank You")
        break

    else:
        print("Invalid Choice")