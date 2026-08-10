from p1 import bubble_sort
from src.p1 import bubble_sort

# Test Case 1: Given input from the instruction
input1 = [21, 400, 8, -3, 77, 99, -16, 55, 111, -36, 28]
print("Test Case 1 (Standard Input):")
print("Input:          ", input1)
print("Expected Output: -36, -16, -3, 8, 21, 28, 55, 77, 99, 111, 400")
print("Actual Output:  ", ", ".join(map(str, bubble_sort(input1.copy()))))
print("--------------------------------------------------")

# Test Case 2: Already sorted array
input2 = [1, 2, 3, 4, 5]
print("Test Case 2 (Already Sorted):")
print("Input:          ", input2)
print("Expected Output: 1, 2, 3, 4, 5")
print("Actual Output:  ", ", ".join(map(str, bubble_sort(input2.copy()))))
print("--------------------------------------------------")

# Test Case 3: Reverse sorted array
input3 = [5, 4, 3, 2, 1]
print("Test Case 3 (Reverse Sorted):")
print("Input:          ", input3)
print("Expected Output: 1, 2, 3, 4, 5")
print("Actual Output:  ", ", ".join(map(str, bubble_sort(input3.copy()))))