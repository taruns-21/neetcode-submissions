from typing import Dict # this adds type hinting for Dict

def count_characters(word: str) -> Dict[str, int]:
    counts = {}
    for char in word:
        if char in counts:
            counts[char] = counts[char] + 1   # seen before, add 1
        else:
            counts[char] = 1                  # first time
    return counts




# don't modify below this line
print(count_characters("hello"))
print(count_characters("world"))
print(count_characters("hello world"))
print(count_characters("this is a longer sentence"))
