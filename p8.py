def is_anagram(s1, s2):
    """
    Time Complexity: O(N + M)
    Space Complexity: O(N + M)
    """
    def clean_string(s):
        cleaned = []
        for char in s:
    
            if char.isalnum():
                cleaned.append(char.lower())
        return cleaned

    cleaned1 = clean_string(s1)
    cleaned2 = clean_string(s2)

    if len(cleaned1) != len(cleaned2):
        return False
    count1 = {}
    for char in cleaned1:
        count1[char] = count1.get(char, 0) + 1

    count2 = {}
    for char in cleaned2:
        count2[char] = count2.get(char, 0) + 1

    return count1 == count2

if __name__ == "__main__":
    print(is_anagram("listen", "silent"))                 # True
    print(is_anagram("debit card", "Bad credit"))         # True
    print(is_anagram("hello", "bye"))                     # False
    print(is_anagram("restful", "fluster"))               # False
    print(is_anagram("listen", "silentt"))                # False
    print(is_anagram("Conversation", "Voices, rant on"))  # True