def get_minor(matrix, row, col):
    """
    Create a minor matrix by removing a specific row and column.
    """
    minor = []

    for i in range(len(matrix)):
        if i == row:
            continue

        new_row = []

        for j in range(len(matrix[i])):
            if j != col:
                new_row.append(matrix[i][j])

        minor.append(new_row)

    return minor


def determinant(matrix):
    """
    Calculate the determinant of a square matrix
    using Laplace expansion along the first row.
    """

    n = len(matrix)

    # Check whether the matrix is square
    for row in matrix:
        if len(row) != n:
            raise ValueError("The matrix must be square.")

    # Base case: determinant of a 0x0 matrix
    if n == 0:
        return 1

    # Base case: determinant of a 1x1 matrix
    if n == 1:
        return matrix[0][0]

    # Base case: determinant of a 2x2 matrix
    if n == 2:
        return (
            matrix[0][0] * matrix[1][1]
            - matrix[0][1] * matrix[1][0]
        )

    det = 0

    # Expand along the first row
    for j in range(n):

        # Calculate the sign of the current term
        sign = (-1) ** j

        # Create the minor matrix
        minor = get_minor(matrix, 0, j)

        # Recursive calculation
        det += sign * matrix[0][j] * determinant(minor)

    return det


def main():
    print("Laplace Expansion - Determinant Calculator")

    n = int(input("Enter the size of the square matrix: "))

    if n < 1:
        print("Matrix size must be at least 1.")
        return

    matrix = []

    print("Enter the matrix elements row by row:")

    for i in range(n):
        row = list(map(float, input().split()))

        if len(row) != n:
            print("Error: Each row must contain exactly", n, "elements.")
            return

        matrix.append(row)

    try:
        result = determinant(matrix)
        print("Determinant =", result)

    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
