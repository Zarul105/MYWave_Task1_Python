"""
Problem 1 - Sorting
Function to sort a list of numbers in ascending order using Bubble Sort algorithm.
Time Complexity: O(n^2) - Worst/Average case, O(n) - Best case
Space Complexity: O(1) - In-place sorting
"""

def bubble_sort(arr):
    
    if not isinstance(arr, list):
        raise ValueError("Input must be a list of numbers")
        
    n = len(arr)
    
    
    for i in range(n - 1):
        swapped = False
        
        
        for j in range(0, n - i - 1):
            
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                
        
        if not swapped:
            break
            
    return arr