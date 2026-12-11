def is_pangram(sentence):
    s = set()
    for c in sentence.upper():
        if c.isalpha():
            s.add(c)
            
    return len(s) == 26
