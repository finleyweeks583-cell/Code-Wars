def disemvowel(string_):
    return "".join(ch for ch in string_ if ch not in "aeiouAEIOU")