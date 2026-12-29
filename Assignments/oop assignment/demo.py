from algebra import Integer, Complex, Matrix, multiply

# Numbers
x, y = Integer.from_string("3"), Complex.from_string("2+1i")
print("x + y =", x + y)
print("x * y =", x * y)
print("x - y =", x - y)
print("x == 3+0i:", x == Complex(3, 0))

# Matrices
m = Matrix.make_matrix_from_string("1 2; 3 4")
n = Matrix.make_matrix_from_string("2 0; 1 2")
u = Matrix.make_unit_matrix(2)
print("m =", m, "n =", n, "u =", u, sep="\n")
print("m + n =", m + n, "m * n =", m * n, sep="\n")
print("10 - m =", Integer(10) - m, sep="\n")
print("i * m =", multiply(Complex(0, 1), m), sep="\n")

# Static methods
print("row 1:", Matrix.get_ith_row(m, 1))
print("col 0:", Matrix.get_ith_col(m, 0))
print("zero?", Matrix.is_zero_matrix(m - m))
print("unit?", Matrix.is_unit_matrix(u))
print("top triangular?", Matrix.is_top_triangular_matrix(n))
print("bottom triangular?", Matrix.is_bottom_triangular_matrix(n))

# Errors
try:
    m + 3
except TypeError as e:
    print("TypeError:", e)
