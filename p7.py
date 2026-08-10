def find_square_root(x):
    """
    Time Complexity: O(log x)
    Space Complexity: O(1)
    """
    if x < 0:
        raise ValueError
    if x == 0 or x == 1:
        return x
        
    left = 0
    right = x
    
    while left <= right:
        mid = (left + right) // 2
        mid_squared = mid * mid
        
        if mid_squared == x:
            return mid
        elif mid_squared < x:
            left = mid + 1
        else:
            right = mid - 1
            
    return -1

if __name__ == "__main__":
    x = 36
    result = find_square_root(x)
    print(f"Input: {x}")
    print(f"Expected: 6")
    print(f"Output: {result}")