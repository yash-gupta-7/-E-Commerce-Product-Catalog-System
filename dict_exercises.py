from collections import defaultdict
from typing import List, Dict

# Q2: Group Anagrams
def group_anagrams(words: List[str]) -> Dict[str, List[str]]:
    """
    Groups a list of words by their anagram signature.
    Two words are anagrams if they contain the same characters in any order.
    """
    anagrams = defaultdict(list)
    for word in words:
        # Sort the characters of the word to create a consistent key (the signature)
        # ''.join(sorted(word)) correctly reconstructs the sorted string.
        signature = ''.join(sorted(word))
        anagrams[signature].append(word)
        
    return dict(anagrams)

# Q3: Fixed Character Frequencies
def char_freq(text: str):
    """
    Counts character frequencies in a text.
    Fixed Bug 1: Uses .get() with a default of 0 to avoid KeyError on first occurrence.
    Fixed Bug 2: Returns a list of (character, frequency) tuples instead of just keys.
    """
    freq = {}
    for char in text:
        # FIX 1: Use .get() to provide a default value if the key doesn't exist
        freq[char] = freq.get(char, 0) + 1
        
    # FIX 2: Sort the items (key-value pairs) based on the value (count), then return them.
    # Alternatively, you could use collections.Counter which does this automatically!
    sorted_freq = sorted(freq.items(), key=lambda item: item[1], reverse=True)
    return sorted_freq

if __name__ == "__main__":
    import pprint
    
    print("--- Q2: Group Anagrams ---")
    words_input = ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']
    print(f"Input: {words_input}")
    grouped = group_anagrams(words_input)
    print("Output:")
    pprint.pprint(grouped)
    
    print("\n--- Q3: Detailed Character Frequencies ---")
    text_input = "hello world!"
    print(f"Input text: '{text_input}'")
    frequencies = char_freq(text_input)
    print("Output (Sorted by highest frequency):")
    pprint.pprint(frequencies)
