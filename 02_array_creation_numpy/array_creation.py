# ============================================================
# NUMPY MASTER COURSE
# DAY 2: ARRAY CREATION
# BEGINNER TO ADVANCED
# ============================================================
#
# TOPICS:
#
# 1. np.array()
# 2. np.arange()
# 3. np.linspace()
# 4. np.zeros()
# 5. np.ones()
# 6. np.full()
# 7. np.eye()
#
# TARGET:
# Python Developer -> AI Engineer
#
# INSTALL:
# python -m pip install numpy
#
# RUN:
# python numpy_day2_array_creation.py
#
# ============================================================
# IMPORTANT THEORY
# ============================================================
#
# NumPy arrays are called ndarrays.
#
# An ndarray has:
#
# ndim     -> Number of dimensions
# shape    -> Size of each dimension
# size     -> Total number of elements
# dtype    -> Element data type
# itemsize -> Bytes per element
# nbytes   -> Total element storage in bytes
#
# EXAMPLE:
#
# a = np.array([[1, 2, 3], [4, 5, 6]])
#
# ndim  = 2
# shape = (2, 3)
# size  = 6
#
# ============================================================

import numpy as np
import unittest


def heading(number, title):

    print("\n" + "=" * 60)
    print(f"EXAMPLE {number}: {title}")
    print("=" * 60)


# ============================================================
# PART 1: np.array()
# ============================================================

# SYNTAX:
#
# np.array(object, dtype=None)
#
# PURPOSE:
# Convert an existing sequence or array-like object
# into a NumPy ndarray.


def example1():

    # Create a one-dimensional integer array.

    a = np.array([10, 20, 30, 40])

    print(a)

    # Output:
    # [10 20 30 40]


def example2():

    # Create an array from a Python tuple.

    a = np.array((10, 20, 30))

    print(a)

    # Output:
    # [10 20 30]


def example3():

    # Create a two-dimensional array.

    a = np.array([[10, 20, 30], [40, 50, 60]])

    print(a)
    print(a.shape)

    # Output:
    # [[10 20 30]
    #  [40 50 60]]
    # (2, 3)


def example4():

    # Create a three-dimensional array.

    a = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

    print(a.shape)
    print(a.ndim)
    print(a.size)

    # Output:
    # (2, 2, 2)
    # 3
    # 8


def example5():

    # Explicitly specify dtype.

    a = np.array([10, 20, 30], dtype=np.float32)

    print(a)
    print(a.dtype)

    # Output:
    # [10. 20. 30.]
    # float32

    # AI CONNECTION:
    # float32 is commonly used in numerical
    # machine-learning computations.


def example6():

    # NumPy determines a common dtype.

    a = np.array([10, 20.5, 30])

    print(a)
    print(a.dtype)

    # Output:
    # [10.  20.5 30. ]
    # float64


def example7():

    # Create a Boolean array.

    a = np.array([True, False, True], dtype=np.bool_)

    print(a)

    # Output:
    # [ True False  True]


def example8():

    # Convert an array into a Python list.

    a = np.array([10, 20, 30])

    result = a.tolist()

    print(result)
    print(type(result).__name__)

    # Output:
    # [10, 20, 30]
    # list


# ============================================================
# PART 2: np.arange()
# ============================================================

# SYNTAX:
#
# np.arange(stop)
# np.arange(start, stop)
# np.arange(start, stop, step)
#
# IMPORTANT:
#
# Start is included.
# Stop is excluded for integer intervals.
#
# Similar to Python range().
#
# For floating-point intervals, prefer linspace()
# when exact sample counts or endpoints matter.


def example9():

    a = np.arange(5)

    print(a)

    # Output:
    # [0 1 2 3 4]


def example10():

    a = np.arange(1, 6)

    print(a)

    # Output:
    # [1 2 3 4 5]


def example11():

    # Generate even numbers.

    a = np.arange(0, 11, 2)

    print(a)

    # Output:
    # [ 0  2  4  6  8 10]


def example12():

    # Generate values in descending order.

    a = np.arange(10, 0, -2)

    print(a)

    # Output:
    # [10  8  6  4  2]


def example13():

    # Generate negative integers.

    a = np.arange(-5, 1)

    print(a)

    # Output:
    # [-5 -4 -3 -2 -1  0]


def example14():

    # Use integer steps, then divide to create
    # predictable decimal values.

    a = np.arange(1, 6) / 10

    print(a)

    # Output:
    # [0.1 0.2 0.3 0.4 0.5]


def example15():

    # Generate 12 values and reshape into 3x4.

    a = np.arange(1, 13).reshape(3, 4)

    print(a)

    # Output:
    # [[ 1  2  3  4]
    #  [ 5  6  7  8]
    #  [ 9 10 11 12]]

    # AI CONNECTION:
    # This is useful for constructing example matrices.


# ============================================================
# PART 3: np.linspace()
# ============================================================

# SYNTAX:
#
# np.linspace(start, stop, num=50, endpoint=True)
#
# PARAMETERS:
#
# start    -> Starting value
# stop     -> Ending value
# num      -> Number of samples
# endpoint -> Include stop when True
#
# IMPORTANT:
#
# Default num = 50
# Default endpoint = True


def example16():

    a = np.linspace(0, 10, 6)

    print(a)

    # Output:
    # [ 0.  2.  4.  6.  8. 10.]


def example17():

    a = np.linspace(0, 1, 5)

    print(a)

    # Output:
    # [0.   0.25 0.5  0.75 1.  ]


def example18():

    # Exclude the endpoint.

    a = np.linspace(0, 10, 5, endpoint=False)

    print(a)

    # Output:
    # [0. 2. 4. 6. 8.]


def example19():

    # Obtain both samples and their spacing.

    samples, step = np.linspace(0, 10, 6, retstep=True)

    print(samples)
    print(step)

    # Output:
    # [ 0.  2.  4.  6.  8. 10.]
    # 2.0


def example20():

    # Create descending evenly spaced values.

    a = np.linspace(10, 0, 6)

    print(a)

    # Output:
    # [10.  8.  6.  4.  2.  0.]


def example21():

    # Create sample values for a mathematical function.
    #
    # y = x^2

    x = np.linspace(-2, 2, 5)

    y = x**2

    print(x)
    print(y)

    # Output:
    # [-2. -1.  0.  1.  2.]
    # [4. 1. 0. 1. 4.]

    # AI CONNECTION:
    # Useful for understanding loss functions.


# ============================================================
# PART 4: np.zeros()
# ============================================================

# SYNTAX:
#
# np.zeros(shape, dtype=float)
#
# PURPOSE:
# Create an array filled with zeros.
#
# COMMON USE CASES:
#
# 1. Initialize accumulators.
# 2. Store intermediate calculations.
# 3. Create masks or placeholders.
# 4. Initialize bias vectors.


def example22():

    a = np.zeros(5)

    print(a)

    # Output:
    # [0. 0. 0. 0. 0.]


def example23():

    a = np.zeros((2, 3), dtype=np.int32)

    print(a)

    # Output:
    # [[0 0 0]
    #  [0 0 0]]


def example24():

    # Create a 3D array of zeros.

    a = np.zeros((2, 2, 3))

    print(a.shape)
    print(a.size)

    # Output:
    # (2, 2, 3)
    # 12


# ============================================================
# PART 5: np.ones()
# ============================================================

# SYNTAX:
#
# np.ones(shape, dtype=float)
#
# PURPOSE:
# Create an array filled with ones.


def example25():

    a = np.ones(5)

    print(a)

    # Output:
    # [1. 1. 1. 1. 1.]


def example26():

    a = np.ones((2, 3), dtype=np.int32)

    print(a)

    # Output:
    # [[1 1 1]
    #  [1 1 1]]


def example27():

    # Scale an array of ones.

    a = np.ones(5) * 10

    print(a)

    # Output:
    # [10. 10. 10. 10. 10.]


# ============================================================
# PART 6: np.full()
# ============================================================

# SYNTAX:
#
# np.full(shape, fill_value, dtype=None)
#
# PURPOSE:
# Fill an array with a specified value.


def example28():

    a = np.full(5, 7)

    print(a)

    # Output:
    # [7 7 7 7 7]


def example29():

    a = np.full((2, 3), 99, dtype=np.int32)

    print(a)

    # Output:
    # [[99 99 99]
    #  [99 99 99]]


def example30():

    # Initialize a floating-point array.

    a = np.full((2, 2), 0.5, dtype=np.float64)

    print(a)

    # Output:
    # [[0.5 0.5]
    #  [0.5 0.5]]


# ============================================================
# PART 7: np.eye()
# ============================================================

# SYNTAX:
#
# np.eye(N, M=None, k=0, dtype=float)
#
# PARAMETERS:
#
# N -> Number of rows
# M -> Number of columns
# k -> Diagonal offset
#
# k = 0  -> Main diagonal
# k = 1  -> Diagonal above main diagonal
# k = -1 -> Diagonal below main diagonal


def example31():

    a = np.eye(3, dtype=np.int32)

    print(a)

    # Output:
    # [[1 0 0]
    #  [0 1 0]
    #  [0 0 1]]


def example32():

    # Create a rectangular matrix.

    a = np.eye(2, 4, dtype=np.int32)

    print(a)

    # Output:
    # [[1 0 0 0]
    #  [0 1 0 0]]


def example33():

    # Diagonal above the main diagonal.

    a = np.eye(4, k=1, dtype=np.int32)

    print(a)

    # Output:
    # [[0 1 0 0]
    #  [0 0 1 0]
    #  [0 0 0 1]
    #  [0 0 0 0]]


def example34():

    # Diagonal below the main diagonal.

    a = np.eye(4, k=-1, dtype=np.int32)

    print(a)

    # Output:
    # [[0 0 0 0]
    #  [1 0 0 0]
    #  [0 1 0 0]
    #  [0 0 1 0]]


# ============================================================
# PART 8: REAL-WORLD AI EXAMPLE
# ============================================================


def example35():

    # CASE STUDY:
    # Initialize a small neural-network layer.
    #
    # Suppose:
    # Input features = 3
    # Output neurons = 2
    #
    # Weight matrix shape = (3, 2)
    # Bias vector shape = (2,)
    #
    # IMPORTANT:
    # Zero weights are used here only to demonstrate
    # array creation and shape compatibility.
    #
    # Real neural-network training normally requires
    # suitable non-identical weight initialization.

    weights = np.zeros((3, 2), dtype=np.float32)

    biases = np.zeros(2, dtype=np.float32)

    # One input sample with three features.
    inputs = np.array([1.0, 2.0, 3.0], dtype=np.float32)

    # Matrix-vector calculation:
    # (3,) @ (3, 2) -> (2,)

    output = inputs @ weights + biases

    print("Weight Shape:", weights.shape)
    print("Bias Shape:", biases.shape)
    print("Output:", output)

    # Output:
    # Weight Shape: (3, 2)
    # Bias Shape: (2,)
    # Output: [0. 0.]


# ============================================================
# PART 9: COMMON ERRORS
# ============================================================


def demonstrate_errors():

    print("\nCOMMON ARRAY CREATION ERRORS")

    # ERROR 1:
    # A zero step is invalid.

    try:
        np.arange(0, 10, 0)

    except ZeroDivisionError:
        print("Error 1: arange step cannot be zero")

    # ERROR 2:
    # Negative dimensions are invalid.

    try:
        np.zeros((-2, 3))

    except ValueError:
        print("Error 2: Negative dimensions are invalid")

    # ERROR 3:
    # Ragged nested lists cannot form a regular
    # numeric ndarray without an object dtype.

    try:
        np.array([[1, 2], [3]])

    except ValueError:
        print("Error 3: Ragged array dimensions")

    # ERROR 4:
    # A negative sample count is invalid.

    try:
        np.linspace(0, 10, -2)

    except ValueError:
        print("Error 4: Negative sample count")

    # Expected Output:
    # COMMON ARRAY CREATION ERRORS
    # Error 1: arange step cannot be zero
    # Error 2: Negative dimensions are invalid
    # Error 3: Ragged array dimensions
    # Error 4: Negative sample count


# ============================================================
# PART 10: AUTOMATED UNIT TESTS
# ============================================================


class TestArrayCreation(unittest.TestCase):

    def test_array_1d(self):

        a = np.array([1, 2, 3])

        np.testing.assert_array_equal(a, [1, 2, 3])

    def test_array_2d(self):

        a = np.array([[1, 2], [3, 4]])

        self.assertEqual(a.shape, (2, 2))

    def test_array_dtype(self):

        a = np.array([1, 2], dtype=np.float32)

        self.assertEqual(a.dtype, np.dtype("float32"))

    def test_arange_default(self):

        a = np.arange(5)

        np.testing.assert_array_equal(a, [0, 1, 2, 3, 4])

    def test_arange_step(self):

        a = np.arange(0, 10, 2)

        np.testing.assert_array_equal(a, [0, 2, 4, 6, 8])

    def test_arange_reverse(self):

        a = np.arange(5, 0, -1)

        np.testing.assert_array_equal(a, [5, 4, 3, 2, 1])

    def test_linspace(self):

        a = np.linspace(0, 1, 3)

        np.testing.assert_allclose(a, [0.0, 0.5, 1.0])

    def test_linspace_endpoint(self):

        a = np.linspace(0, 10, 5, endpoint=False)

        np.testing.assert_allclose(a, [0, 2, 4, 6, 8])

    def test_zeros(self):

        a = np.zeros((2, 3))

        self.assertEqual(a.shape, (2, 3))
        self.assertTrue(np.all(a == 0))

    def test_ones(self):

        a = np.ones((2, 3))

        self.assertTrue(np.all(a == 1))

    def test_full(self):

        a = np.full((2, 3), 7)

        self.assertTrue(np.all(a == 7))

    def test_eye(self):

        a = np.eye(3)

        np.testing.assert_array_equal(a, [[1, 0, 0], [0, 1, 0], [0, 0, 1]])

    def test_eye_offset(self):

        a = np.eye(3, k=1)

        np.testing.assert_array_equal(a, [[0, 1, 0], [0, 0, 1], [0, 0, 0]])

    def test_negative_shape(self):

        with self.assertRaises(ValueError):
            np.zeros((-1, 2))

    def test_ragged_array(self):

        with self.assertRaises(ValueError):
            np.array([[1, 2], [3]])

    def test_neural_layer_shapes(self):

        weights = np.zeros((3, 2))
        biases = np.zeros(2)

        inputs = np.array([1.0, 2.0, 3.0])

        output = inputs @ weights + biases

        self.assertEqual(output.shape, (2,))

        np.testing.assert_array_equal(output, [0.0, 0.0])


# ============================================================
# PART 11: INTERVIEW QUESTIONS AND ANSWERS
# ============================================================
#
# Q1. What is np.array()?
#
# Answer:
# It creates an ndarray from array-like input.
#
#
# Q2. What is the difference between array and arange?
#
# Answer:
# array() converts existing data.
# arange() generates regularly spaced values.
#
#
# Q3. Difference between arange and linspace?
#
# Answer:
# arange() uses step size.
# linspace() uses number of samples.
#
#
# Q4. Does arange include the stop value?
#
# Answer:
# Normally no.
# Floating-point rounding can cause exceptions
# to this intuitive rule.
#
#
# Q5. Does linspace include the endpoint?
#
# Answer:
# Yes, by default.
# Use endpoint=False to exclude it.
#
#
# Q6. What is the default dtype of zeros?
#
# Answer:
# float64 by default.
#
#
# Q7. What is the difference between zeros and ones?
#
# Answer:
# zeros() initializes elements with zero.
# ones() initializes elements with one.
#
#
# Q8. What is np.full()?
#
# Answer:
# It creates an array filled with a specified value.
#
#
# Q9. What is np.eye()?
#
# Answer:
# It creates a 2D array with ones on a selected
# diagonal and zeros elsewhere.
#
#
# Q10. What does k mean in np.eye()?
#
# Answer:
# It selects the diagonal offset.
#
#
# Q11. Can np.eye() create rectangular arrays?
#
# Answer:
# Yes. Specify N and M.
#
#
# Q12. What happens when array dimensions are invalid?
#
# Answer:
# NumPy raises an exception.
#
#
# Q13. Why specify dtype during array creation?
#
# Answer:
# To control element representation,
# memory consumption, and numerical precision.
#
#
# Q14. Why is linspace useful in machine learning?
#
# Answer:
# It creates controlled numerical sample points,
# useful for experiments and function evaluation.
#
#
# Q15. Why should neural-network weights not all
# be initialized to the same value?
#
# Answer:
# Identical initialization can prevent neurons
# from learning distinct features due to symmetry.
#
#
# Q16. What is the difference between eye and identity?
#
# Answer:
# eye() supports rectangular shapes and diagonal offsets.
# identity() creates a square identity matrix.
#
#
# Q17. What does np.zeros((2, 3, 4)) create?
#
# Answer:
# A three-dimensional array with shape (2, 3, 4).
# It contains 24 elements.
#
#
# Q18. What is the time complexity of initializing
# an array containing n elements?
#
# Answer:
# Initializing all n elements generally requires
# O(n) work.
#
#
# Q19. Why use np.arange().reshape()?
#
# Answer:
# To create predictable multidimensional
# arrays for testing and numerical experiments.
#
#
# Q20. What should you consider before choosing
# an array creation function?
#
# Answer:
# Source data, desired shape, dtype,
# initialization values, and numerical precision.


# ============================================================
# PART 12: PRACTICE CHALLENGES
# ============================================================
#
# BEGINNER:
#
# 1. Create an array from 1 to 100.
# 2. Create an array of even numbers from 2 to 50.
# 3. Create an array of odd numbers from 1 to 49.
# 4. Create a 5x5 zero matrix.
# 5. Create a 4x4 matrix filled with ones.
#
# INTERMEDIATE:
#
# 6. Create a 3x4 matrix filled with 25.
# 7. Create a 5x5 identity matrix.
# 8. Create 11 equally spaced values from 0 to 1.
# 9. Create a 4x4 matrix using arange and reshape.
# 10. Create a diagonal matrix with an offset of 1.
#
# ADVANCED:
#
# 11. Create a 3D tensor of shape (2, 3, 4).
# 12. Create a matrix with different diagonal offsets.
# 13. Compare float32 and float64 storage sizes.
# 14. Create 100 equally spaced samples in [-1, 1].
# 15. Generate values for y = x^2 + 2x + 1.
#
# AI ENGINEERING:
#
# 16. Initialize a bias vector for 128 neurons.
# 17. Initialize a 64x32 weight matrix.
# 18. Create an input tensor of shape (32, 10).
# 19. Create a 3x3 identity transformation.
# 20. Create a 100-point grid for a loss function.


# ============================================================
# PART 13: MAIN PROGRAM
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
    example31,
    example32,
    example33,
    example34,
    example35,
]


def main():

    print("=" * 60)
    print("NUMPY DAY 2: ARRAY CREATION")
    print("=" * 60)

    print("NumPy Version:", np.__version__)

    for number, example in enumerate(EXAMPLES, start=1):

        heading(number, example.__name__)

        example()

    demonstrate_errors()

    print("\nALL 35 EXAMPLES COMPLETED")


# ============================================================
# PART 14: EXECUTION AND UNIT TESTS
# ============================================================

if __name__ == "__main__":

    main()

    print("\nRUNNING AUTOMATED UNIT TESTS\n")

    unittest.main(argv=["ignored"], exit=False, verbosity=2)


# ============================================================
# FINAL REVISION NOTES
# ============================================================
#
# 1. np.array() creates arrays from existing data.
# 2. np.arange() generates values using a step.
# 3. np.linspace() generates a specified sample count.
# 4. np.zeros() creates zero-filled arrays.
# 5. np.ones() creates one-filled arrays.
# 6. np.full() fills arrays with a chosen value.
# 7. np.eye() creates diagonal-one matrices.
# 8. Shape determines array dimensions.
# 9. dtype controls element representation.
# 10. Explicit dtype improves predictability.
# 11. arange normally excludes stop.
# 12. linspace includes stop by default.
# 13. eye supports diagonal offsets.
# 14. zeros and ones accept multidimensional shapes.
# 15. full supports custom initialization values.
# 16. reshape reorganizes array dimensions.
# 17. Array creation is foundational for AI tensors.
# 18. Neural-network biases can be zero-initialized.
# 19. Weight initialization requires careful design.
# 20. Automated tests help validate array behavior.
#
# ============================================================
# END OF DAY 2
# ============================================================
