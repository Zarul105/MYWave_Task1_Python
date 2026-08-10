def find_intersection(list1, list2):
    """
    Time Complexity: O(N + M)
    Space Complexity: O(N)
    """
    if not list1 or not list2:
        return []
        
    
    seen = {}
    for item in list1:
        seen[item] = True
        
    intersection = []
    
    for item in list2:
        if item in seen:
            intersection.append(item)
            
            del seen[item]
            
    return intersection

if __name__ == "__main__":
    l1 = [4, 5, 2, 3, 1, 6]
    l2 = [8, 7, 6, 9, 4, 5]
    result = find_intersection(l1, l2)
    print("Expected: 4, 5, 6")
    print(f"Output: {', '.join(map(str, sorted(result)))}")