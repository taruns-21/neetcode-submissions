def remove_fourth_character(word: str) -> str:
    fst_word = word[:3]
    sec_word = word[4:]
    return fst_word + sec_word


# do not modify below this line
print(remove_fourth_character("NeetCode"))
print(remove_fourth_character("Hello"))
