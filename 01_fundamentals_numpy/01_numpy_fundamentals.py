# ============================================================
# NUMPY MASTER COURSE
# DAY 1: COMPLETE NUMPY FUNDAMENTALS
# ============================================================
#
# TARGET:
# Java Developer -> Python Developer -> AI Engineer
#
# REQUIREMENTS:
# Python 3.10+
# NumPy 2.x recommended
#
# INSTALLATION:
# python -m pip install numpy
#
# EXECUTION:
# python numpy_day1_fundamentals.py
#
# ============================================================
# THEORY: WHAT IS NUMPY?
# ============================================================
#
# NumPy stands for Numerical Python.
#
# NumPy is used for:
#
# 1. Numerical calculations
# 2. Multidimensional arrays
# 3. Matrix operations
# 4. Statistical calculations
# 5. Scientific computing
# 6. Machine learning
# 7. AI model calculations
# 8. Image processing
# 9. Data analysis
# 10. Vector and tensor operations
#
# ============================================================
# WHY NUMPY INSTEAD OF PYTHON LISTS?
# ============================================================
#
# Python lists:
# - Can store different types of objects.
# - Store references to Python objects.
# - Are flexible general-purpose containers.
#
# NumPy arrays:
# - Usually store elements of one data type.
# - Support multidimensional data.
# - Support elementwise mathematical operations.
# - Can use compact numeric memory representations.
# - Support broadcasting and vectorization.
#
# JAVA COMPARISON:
#
# Java int[]       -> NumPy 1D integer array
# Java double[][]  -> NumPy 2D floating-point array
#
# However, NumPy supports arbitrary numbers of dimensions.
#
# ============================================================
# IMPORTS
# ============================================================

import numpy as np
import unittest


def heading(number, title):
    """Display a heading before each example."""

    print("\n" + "=" * 60)
    print(f"EXAMPLE {number}: {title}")
    print("=" * 60)


# ============================================================
# SECTION 1: INTRODUCTION
# ============================================================


def example1():

    # np.array() converts a sequence into an ndarray.

    numbers = np.array([10, 20, 30, 40])

    print(numbers)

    # Expected Output:
    # [10 20 30 40]

    # Notice:
    # NumPy prints numeric arrays without commas.


def example2():

    # type() identifies the Python object type.

    numbers = np.array([10, 20, 30])

    print(type(numbers).__name__)

    # Expected Output:
    # ndarray

    # ndarray means N-dimensional array.


def example3():

    # Compare a Python list with a NumPy array.

    python_list = [10, 20, 30]

    numpy_array = np.array([10, 20, 30])

    print(python_list)
    print(numpy_array)

    # Expected Output:
    # [10, 20, 30]
    # [10 20 30]


def example4():

    # Python list multiplication repeats the list.
    # NumPy multiplication performs elementwise arithmetic.

    python_list = [10, 20, 30]

    numpy_array = np.array([10, 20, 30])

    print(python_list * 2)
    print(numpy_array * 2)

    # Expected Output:
    # [10, 20, 30, 10, 20, 30]
    # [20 40 60]

    # AI CONNECTION:
    # Elementwise operations are used throughout ML.


# ============================================================
# SECTION 2: ARRAY DIMENSIONS
# ============================================================


def example5():

    # A scalar array has zero dimensions.

    a = np.array(100)

    print(a)
    print("Dimensions:", a.ndim)
    print("Shape:", a.shape)

    # Expected Output:
    # 100
    # Dimensions: 0
    # Shape: ()


def example6():

    # A 1D array has one axis.

    a = np.array([10, 20, 30])

    print(a)
    print("Dimensions:", a.ndim)
    print("Shape:", a.shape)

    # Expected Output:
    # [10 20 30]
    # Dimensions: 1
    # Shape: (3,)


def example7():

    # A 2D array has rows and columns.

    a = np.array([[10, 20, 30], [40, 50, 60]])

    print(a)
    print("Dimensions:", a.ndim)
    print("Shape:", a.shape)

    # Expected Output:
    # [[10 20 30]
    #  [40 50 60]]
    # Dimensions: 2
    # Shape: (2, 3)


def example8():

    # A 3D array can be viewed as a collection
    # of 2D arrays.

    a = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

    print("Dimensions:", a.ndim)
    print("Shape:", a.shape)
    print("Elements:", a.size)

    # Expected Output:
    # Dimensions: 3
    # Shape: (2, 2, 2)
    # Elements: 8

    # AI CONNECTION:
    # Image batches and tensor data often use
    # three or more dimensions.


# ============================================================
# SECTION 3: ARRAY ATTRIBUTES
# ============================================================


def example9():

    a = np.array([[10, 20, 30], [40, 50, 60]], dtype=np.int32)

    print("ndim:", a.ndim)
    print("shape:", a.shape)
    print("size:", a.size)
    print("dtype:", a.dtype)
    print("itemsize:", a.itemsize)
    print("nbytes:", a.nbytes)

    # Expected Output:
    # ndim: 2
    # shape: (2, 3)
    # size: 6
    # dtype: int32
    # itemsize: 4
    # nbytes: 24

    # EXPLANATION:
    #
    # ndim:
    # Number of dimensions.
    #
    # shape:
    # Number of elements along each dimension.
    #
    # size:
    # Total number of elements.
    #
    # dtype:
    # Stored element data type.
    #
    # itemsize:
    # Bytes required for one element.
    #
    # nbytes:
    # Bytes occupied by the array elements.
    #
    # nbytes = size * itemsize


# ============================================================
# SECTION 4: ARRAY DATA TYPES
# ============================================================


def example10():

    integers = np.array([10, 20], dtype=np.int32)

    floats = np.array([10.5, 20.5], dtype=np.float64)

    booleans = np.array([True, False], dtype=np.bool_)

    print(integers.dtype)
    print(floats.dtype)
    print(booleans.dtype)

    # Expected Output:
    # int32
    # float64
    # bool


def example11():

    # NumPy determines a common dtype when constructing
    # an array from compatible mixed numeric values.

    a = np.array([10, 20.5, 30])

    print(a)
    print(a.dtype)

    # Expected Output:
    # [10.  20.5 30. ]
    # float64


def example12():

    # astype() converts array elements to another dtype.

    a = np.array([10.9, 20.8, 30.7])

    b = a.astype(np.int32)

    print(b)

    # Expected Output:
    # [10 20 30]

    # IMPORTANT:
    # Float-to-integer conversion truncates toward zero
    # for representable finite values.


def example13():

    # Demonstrate integer overflow and safe conversion.

    a = np.array([127], dtype=np.int8)

    print("Original:", a)

    # Widen before arithmetic.
    b = a.astype(np.int16) + 1

    print("After widening:", b)

    # Expected Output:
    # Original: [127]
    # After widening: [128]

    # IMPORTANT:
    # int8 range is -128 to 127.
    # Choosing an appropriate dtype avoids overflow.


# ============================================================
# SECTION 5: ARRAY CREATION FUNCTIONS
# ============================================================


def example14():

    # zeros() initializes elements with zero.

    a = np.zeros(5, dtype=np.int32)

    print(a)

    # Expected Output:
    # [0 0 0 0 0]


def example15():

    # ones() initializes elements with one.

    a = np.ones((2, 3), dtype=np.int32)

    print(a)

    # Expected Output:
    # [[1 1 1]
    #  [1 1 1]]


def example16():

    # full() initializes elements with a chosen value.

    a = np.full((2, 3), 7)

    print(a)

    # Expected Output:
    # [[7 7 7]
    #  [7 7 7]]


def example17():

    # arange(start, stop, step)
    # The stop value is excluded.

    a = np.arange(1, 11, 2)

    print(a)

    # Expected Output:
    # [1 3 5 7 9]


def example18():

    # linspace(start, stop, num)
    # Produces evenly spaced values.
    # Endpoint is included by default.

    a = np.linspace(0, 10, 6)

    print(a)

    # Expected Output:
    # [ 0.  2.  4.  6.  8. 10.]


def example19():

    # eye() creates a 2D array with ones
    # on the main diagonal.

    a = np.eye(3, dtype=np.int32)

    print(a)

    # Expected Output:
    # [[1 0 0]
    #  [0 1 0]
    #  [0 0 1]]

    # AI CONNECTION:
    # Identity matrices are important in linear algebra.


# ============================================================
# SECTION 6: INDEXING
# ============================================================


def example20():

    a = np.array([10, 20, 30, 40])

    print(a[0])
    print(a[-1])
    print(a[2])

    # Expected Output:
    # 10
    # 40
    # 30


def example21():

    # 2D indexing:
    # array[row, column]

    a = np.array([[10, 20, 30], [40, 50, 60]])

    print(a[0, 0])
    print(a[1, 2])

    # Expected Output:
    # 10
    # 60


def example22():

    # NumPy arrays are mutable.

    a = np.array([10, 20, 30])

    a[1] = 200

    print(a)

    # Expected Output:
    # [ 10 200  30]


# ============================================================
# SECTION 7: SLICING
# ============================================================


def example23():

    # Syntax:
    # array[start:stop:step]
    #
    # Stop is excluded.

    a = np.array([10, 20, 30, 40, 50])

    print(a[1:4])
    print(a[:3])
    print(a[::2])

    # Expected Output:
    # [20 30 40]
    # [10 20 30]
    # [10 30 50]


def example24():

    a = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])

    # Select first two rows and last two columns.

    print(a[:2, 1:])

    # Expected Output:
    # [[20 30]
    #  [50 60]]


def example25():

    # Basic slicing generally returns a view.
    # The view shares data with the original array.

    a = np.array([10, 20, 30, 40])

    b = a[1:3]

    b[0] = 999

    print(a)
    print(b)

    # Expected Output:
    # [ 10 999  30  40]
    # [999  30]

    # IMPORTANT:
    # Modifying a view can modify the original array.


# ============================================================
# SECTION 8: BASIC MATHEMATICS
# ============================================================


def example26():

    a = np.array([10, 20, 30])
    b = np.array([1, 2, 3])

    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    print("Division:", a / b)

    # Expected Output:
    # Addition: [11 22 33]
    # Subtraction: [ 9 18 27]
    # Multiplication: [10 40 90]
    # Division: [10. 10. 10.]


def example27():

    a = np.array([10, 20, 30, 40])

    print("Sum:", np.sum(a))
    print("Mean:", np.mean(a))
    print("Maximum:", np.max(a))
    print("Minimum:", np.min(a))

    # Expected Output:
    # Sum: 100
    # Mean: 25.0
    # Maximum: 40
    # Minimum: 10


# ============================================================
# SECTION 9: BROADCASTING
# ============================================================


def example28():

    # Broadcasting allows operations between arrays
    # whose shapes are compatible.
    #
    # Example:
    # (2, 3) + (3,) -> (2, 3)
    #
    # NumPy aligns dimensions from the right.

    a = np.array([[1, 2, 3], [4, 5, 6]])

    b = np.array([10, 20, 30])

    print(a + b)

    # Expected Output:
    # [[11 22 33]
    #  [14 25 36]]


# ============================================================
# SECTION 10: BOOLEAN INDEXING
# ============================================================


def example29():

    a = np.array([10, 20, 30, 40, 50])

    # Generate a Boolean mask.

    mask = a > 25

    print(mask)

    # Select elements where the mask is True.

    print(a[mask])

    # Expected Output:
    # [False False  True  True  True]
    # [30 40 50]

    # AI CONNECTION:
    # Boolean masks are useful for data filtering.


# ============================================================
# SECTION 11: REAL-WORLD AI FOUNDATION
# ============================================================


def example30():

    # CASE STUDY:
    # Normalize numerical features.
    #
    # Min-max normalization:
    #
    # normalized = (x - min) / (max - min)
    #
    # This maps values into the range [0, 1]
    # when max > min.

    marks = np.array([40.0, 60.0, 80.0, 100.0])

    minimum = np.min(marks)
    maximum = np.max(marks)

    normalized = (marks - minimum) / (maximum - minimum)

    print(normalized)

    # Expected Output:
    # [0.         0.33333333 0.66666667 1.        ]

    # IMPORTANT:
    # Real implementations must handle constant inputs
    # to avoid division by zero.
    #
    # ML CONNECTION:
    # Normalization is one technique used when
    # preparing numerical features for models.


# ============================================================
# SECTION 12: COMMON NUMPY ERRORS
# ============================================================


def demonstrate_errors():

    print("\nCOMMON NUMPY ERRORS")

    # ERROR 1: Index out of bounds

    a = np.array([10, 20, 30])

    try:
        print(a[10])
    except IndexError:
        print("IndexError: Index is outside the array")

    # ERROR 2: Incompatible reshape

    try:
        np.arange(5).reshape(2, 3)
    except ValueError:
        print("ValueError: Incompatible reshape")

    # ERROR 3: Incompatible broadcasting

    try:
        np.ones((2, 3)) + np.ones((4,)) # type: ignore
    except ValueError:
        print("ValueError: Incompatible broadcasting")

    # Expected Output:
    # COMMON NUMPY ERRORS
    # IndexError: Index is outside the array
    # ValueError: Incompatible reshape
    # ValueError: Incompatible broadcasting


# ============================================================
# SECTION 13: AUTOMATED UNIT TESTS
# ============================================================


class TestNumPyFundamentals(unittest.TestCase):

    def test_array_creation(self):

        a = np.array([10, 20, 30])

        np.testing.assert_array_equal(a, [10, 20, 30])

    def test_dimensions(self):

        a = np.zeros((2, 3))

        self.assertEqual(a.ndim, 2)
        self.assertEqual(a.shape, (2, 3))
        self.assertEqual(a.size, 6)

    def test_dtype(self):

        a = np.array([1, 2, 3], dtype=np.int32)

        self.assertEqual(a.dtype, np.dtype("int32"))

    def test_itemsize(self):

        a = np.array([1, 2], dtype=np.float64)

        self.assertEqual(a.itemsize, 8)

    def test_arange(self):

        a = np.arange(1, 6)

        np.testing.assert_array_equal(a, [1, 2, 3, 4, 5])

    def test_linspace(self):

        a = np.linspace(0, 10, 3)

        np.testing.assert_allclose(a, [0.0, 5.0, 10.0])

    def test_indexing(self):

        a = np.array([[1, 2], [3, 4]])

        self.assertEqual(a[1, 0], 3)

    def test_slicing(self):

        a = np.array([10, 20, 30, 40])

        np.testing.assert_array_equal(a[1:3], [20, 30])

    def test_view(self):

        a = np.array([10, 20, 30])

        b = a[1:]

        b[0] = 999

        self.assertEqual(a[1], 999)

    def test_copy(self):

        a = np.array([10, 20, 30])

        b = a.copy()

        b[0] = 999

        self.assertEqual(a[0], 10)

    def test_arithmetic(self):

        a = np.array([1, 2, 3])

        np.testing.assert_array_equal(a * 2, [2, 4, 6])

    def test_broadcasting(self):

        a = np.array([[1, 2, 3], [4, 5, 6]])

        b = np.array([10, 20, 30])

        expected = np.array([[11, 22, 33], [14, 25, 36]])

        np.testing.assert_array_equal(a + b, expected)

    def test_boolean_indexing(self):

        a = np.array([10, 20, 30, 40])

        result = a[a > 20]

        np.testing.assert_array_equal(result, [30, 40])

    def test_statistics(self):

        a = np.array([10, 20, 30])

        self.assertEqual(np.sum(a), 60)
        self.assertEqual(np.mean(a), 20.0)

    def test_normalization(self):

        a = np.array([0.0, 50.0, 100.0])

        result = (a - a.min()) / (a.max() - a.min())

        np.testing.assert_allclose(result, [0.0, 0.5, 1.0])


# ============================================================
# SECTION 14: INTERVIEW QUESTIONS
# ============================================================
#
# Q1. What is NumPy?
#
# Answer:
# NumPy is a numerical computing library providing
# multidimensional arrays and mathematical operations.
#
#
# Q2. What is ndarray?
#
# Answer:
# ndarray is NumPy's N-dimensional array class.
#
#
# Q3. What is the difference between list and ndarray?
#
# Answer:
# Lists are flexible containers of Python objects.
# NumPy arrays generally use homogeneous typed storage
# and support vectorized numerical operations.
#
#
# Q4. What does ndim mean?
#
# Answer:
# Number of dimensions.
#
#
# Q5. What does shape mean?
#
# Answer:
# Length of each dimension.
#
#
# Q6. What does size mean?
#
# Answer:
# Total number of elements.
#
#
# Q7. What does dtype mean?
#
# Answer:
# Data type of array elements.
#
#
# Q8. What is itemsize?
#
# Answer:
# Number of bytes used by one array element.
#
#
# Q9. What is broadcasting?
#
# Answer:
# A mechanism for operating on arrays with
# compatible shapes.
#
#
# Q10. What is vectorization?
#
# Answer:
# Expressing operations on whole arrays instead
# of writing explicit Python loops for each element.
#
#
# Q11. What is a view?
#
# Answer:
# An array that shares underlying data with another.
#
#
# Q12. What is a copy?
#
# Answer:
# An array with independent data storage.
#
#
# Q13. Difference between arange and linspace?
#
# Answer:
# arange uses a step.
# linspace uses a specified number of samples.
#
#
# Q14. What is Boolean indexing?
#
# Answer:
# Selecting elements using a Boolean condition.
#
#
# Q15. Why is NumPy important for AI?
#
# Answer:
# It provides foundational numerical operations
# used to understand tensors, vectors, matrices,
# statistics, and machine learning algorithms.


# ============================================================
# SECTION 15: PRACTICE EXERCISES
# ============================================================
#
# EASY:
#
# 1. Create a 1D array containing 1 to 20.
# 2. Create a 3x3 array of zeros.
# 3. Create a 4x4 array of ones.
# 4. Create an identity matrix of size 5.
# 5. Find the shape and dimensions of a 3D array.
#
# INTERMEDIATE:
#
# 6. Extract even numbers using Boolean indexing.
# 7. Replace negative values with zero.
# 8. Calculate row-wise sums.
# 9. Calculate column-wise averages.
# 10. Normalize a numerical array.
#
# CHALLENGING:
#
# 11. Convert a 1D array into a 3x4 matrix.
# 12. Find the second-largest distinct value.
# 13. Reverse rows of a matrix.
# 14. Reverse columns of a matrix.
# 15. Explain why modifying a slice changes its source.
#
# AI FOUNDATION:
#
# 16. Normalize student marks into [0, 1].
# 17. Represent three feature vectors as a matrix.
# 18. Calculate the mean of each feature.
# 19. Subtract feature means using broadcasting.
# 20. Compare elementwise multiplication with
#     matrix multiplication.


# ============================================================
# SECTION 16: MAIN PROGRAM
# ============================================================

EXAMPLES = [
    example1,
    example2,
    example3,
    example4,
    example5,
    example6,
    example7,
    example8,
    example9,
    example10,
    example11,
    example12,
    example13,
    example14,
    example15,
    example16,
    example17,
    example18,
    example19,
    example20,
    example21,
    example22,
    example23,
    example24,
    example25,
    example26,
    example27,
    example28,
    example29,
    example30,
]


def main():

    print("=" * 60)
    print("NUMPY DAY 1: COMPLETE FUNDAMENTALS")
    print("=" * 60)

    print("NumPy Version:", np.__version__)

    for number, example in enumerate(EXAMPLES, start=1):

        heading(number, example.__name__)

        example()

    demonstrate_errors()

    print("\nALL 30 FUNDAMENTAL EXAMPLES COMPLETED")


# ============================================================
# SECTION 17: EXECUTION
# ============================================================

if __name__ == "__main__":

    main()

    print("\nRUNNING AUTOMATED UNIT TESTS\n")

    unittest.main(argv=["ignored"], exit=False, verbosity=2)


# ============================================================
# FINAL REVISION NOTES
# ============================================================
#
# 1. NumPy is a numerical computing library.
# 2. ndarray is the core NumPy data structure.
# 3. Arrays can have zero or more dimensions.
# 4. ndim gives the number of dimensions.
# 5. shape gives the size of each dimension.
# 6. size gives the total number of elements.
# 7. dtype describes the element data type.
# 8. itemsize gives bytes per element.
# 9. nbytes gives total element-storage bytes.
# 10. array() creates arrays from data.
# 11. zeros() creates zero-filled arrays.
# 12. ones() creates one-filled arrays.
# 13. full() creates arrays filled with a value.
# 14. arange() creates sequences using a step.
# 15. linspace() creates evenly spaced samples.
# 16. eye() creates an identity-like matrix.
# 17. Indexing retrieves individual elements.
# 18. Slicing retrieves portions of arrays.
# 19. Basic slicing generally returns views.
# 20. copy() creates independent storage.
# 21. NumPy supports elementwise arithmetic.
# 22. Broadcasting combines compatible shapes.
# 23. Boolean indexing filters array elements.
# 24. Aggregation functions summarize data.
# 25. NumPy is foundational for AI mathematics.
#
# ============================================================
# END OF DAY 1
# ============================================================
