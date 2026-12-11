def rotate(text, key):
    res = ''
    for c in text:
        if c == ' ':
            res += ' '
        elif c.isalpha():
            n = (ord(c.lower()) - ord('a') + key) % 26
            new_c = chr(n + ord('a'))
            if c.islower():
                res += new_c
            else:
                res += new_c.upper()
        else:
            res += c

    return res
