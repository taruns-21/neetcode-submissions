def concatenate(s1: str, s2: str) -> str:
    strings = s1 + s2
    if len(strings) > 10:
        return "Too long!"
    else:
        return strings



# do not modify below this line
print(concatenate("He", "llo"))
print(concatenate("Hello ", "world!"))
print(concatenate("Length", "of10"))
