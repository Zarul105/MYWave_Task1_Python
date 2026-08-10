import unicodedata

def find_max_occurrence_char(s):
    
    if not s:
        return None, 0
        
    counts = {}
    for char in s:
        if char.isspace():
            continue
        if unicodedata.category(char).startswith('P'):
            continue
            
        counts[char] = counts.get(char, 0) + 1
        
    if not counts:
        return None, 0
        
    max_char = None
    max_count = -1
    
    for char, count in counts.items():
        if count > max_count:
            max_count = count
            max_char = char
            
    return max_char, max_count

if __name__ == "__main__":
    text = "Hello, world!"
    char, count = find_max_occurrence_char(text)
    print(f"Input: {text}")
    print(f"Expected: Character: 'l', Occurrence: 3")
    print(f"Output: Character: '{char}', Occurrence: {count}")