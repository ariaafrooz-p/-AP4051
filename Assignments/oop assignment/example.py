from algebra import AlgebraicElement, Integer, Complex, Matrix, multiply

x = Integer(3)
y = Complex(2, 1)
assert isinstance(x, AlgebraicElement)
assert isinstance(y, AlgebraicElement)
assert (x + y) == Complex(5, 1)
assert (x * y) == Complex(6, 3)
assert (Integer(8) - Integer(5)) == Integer(3)
assert Integer.from_string("-12") == Integer(-12)
assert Complex.from_string("5+2i") == Complex(5, 2)

m = Matrix.make_matrix_from_string("1 2; 3 4")
n = Matrix.make_matrix_from_string("2 0; 1 2")
assert Matrix.get_ith_row(m, 1) == [Integer(3), Integer(4)]
assert Matrix.get_ith_col(m, 0) == [Integer(1), Integer(3)]
assert (m * n) == Matrix.make_matrix_from_string("4 4; 10 8")
assert (Integer(2) + m) == (m + Integer(2))
assert multiply(m, Integer(2)) == m * Integer(2)
assert Matrix.is_unit_matrix(Matrix.make_unit_matrix(3))
assert not Matrix.is_unit_matrix(m)

# The abstract base class must not be instantiated:
# AlgebraicElement()  -> TypeError