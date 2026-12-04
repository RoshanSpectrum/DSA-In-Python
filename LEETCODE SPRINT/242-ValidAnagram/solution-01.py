#Pattern Frequency Counting

''' 1. Two strings s and t are anagrams if they contain the exact same characters with identical counts. 
2. First check len(s) == len(t). Count frequencies in s and decrement while scanning t (or compare Counter(s) == Counter(t)).'''

def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    counts: dict[str, int] = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1

    for ch in t:
        if counts.get(ch, 0) == 0:
            return False
        counts[ch] -= 1

    return True

''' 1. Sorting trade-off: sorted(s) == sorted(t) is super short, but takes O(n log n) time vs. O(n) time for hash counting.

    2. Complexity: O(n) time, O(k) space where k is the number of unique characters.'''
