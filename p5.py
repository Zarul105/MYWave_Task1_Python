def find_symmetric_difference(list1, list2):
    """
    
    Time Complexity: O(N + M)
    Space Complexity: O(N + M)
    """
    dict1 = {}
    for item in list1:
        dict1[item] = True
        
    dict2 = {}
    for item in list2:
        dict2[item] = True
        
    symmetric_diff = []
    
    for item in list1:
        if item not in dict2:
            already_added = False
            for existing in symmetric_diff:
                if existing == item:
                    already_added = True
                    break
            if not already_added:
                symmetric_diff.append(item)
                
    for item in list2:
        if item not in dict1:
            already_added = False
            for existing in symmetric_diff:
                if existing == item:
                    already_added = True
                    break
            if not already_added:
                symmetric_diff.append(item)
                
    return symmetric_diff

if __name__ == "__main__":
    l1 = [4, 5, 2, 3, 1, 6]
    l2 = [8, 7, 6, 9, 4, 5]
    result = find_symmetric_difference(l1, l2)
    print("Expected: 1, 2, 3, 7, 8, 9")
    print(f"Output: {', '.join(map(str, sorted(result)))}")