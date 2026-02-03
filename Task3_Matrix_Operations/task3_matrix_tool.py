import numpy as np

def input_matrix(rows, cols, name):
    print(f"\nEnter elements for {name}:")
    matrix = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        matrix.append(row)
    return np.array(matrix)

def display_menu():
    print("\n===== MATRIX OPERATIONS TOOL =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Transpose")
    print("5. Determinant")
    print("6. Exit")

# Matrix size input
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

matrix1 = input_matrix(rows, cols, "Matrix 1")
matrix2 = input_matrix(rows, cols, "Matrix 2")

while True:
    display_menu()
    choice = input("Choose an operation (1-6): ")

    if choice == "1":
        print("\nAddition Result:")
        print(matrix1 + matrix2)

    elif choice == "2":
        print("\nSubtraction Result:")
        print(matrix1 - matrix2)

    elif choice == "3":
        if cols != rows:
            print("❌ Multiplication not possible (invalid dimensions)")
        else:
            print("\nMultiplication Result:")
            print(np.dot(matrix1, matrix2))

    elif choice == "4":
        print("\nTranspose of Matrix 1:")
        print(matrix1.T)

    elif choice == "5":
        if rows != cols:
            print(" Determinant only possible for square matrix")
        else:
            print("\nDeterminant of Matrix 1:")
            print(np.linalg.det(matrix1))

    elif choice == "6":
        print("Exiting program...")
        break

    else:
        print(" Invalid choice, try again.")
