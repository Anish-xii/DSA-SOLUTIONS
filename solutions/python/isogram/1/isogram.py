def is_isogram(phrase):
    s = set()
    for c in phrase.lower():
        if c.isalpha():
            if c not in s:
                s.add(c)
            else:
                return False
    return True
