def is_valid(isbn):
    isbn = isbn.replace('-', '')
    # Need to have exactly 10 char
    if len(isbn) != 10:
        return False
    # First 9 chars should be nums
    if not isbn[:9].isdigit():
        return False
    # Last char can be num or X
    if not (isbn[9].isdigit() or isbn[9]=='X'):
        return False
    
    digit = []
    for c in isbn:
        if c.isdigit():
            digit.append(int(c))
        elif c == 'X':
            digit.append(10)
    total = 0
    for i, n in enumerate(digit):
        total += n * (10-i)

    return total%11 == 0
