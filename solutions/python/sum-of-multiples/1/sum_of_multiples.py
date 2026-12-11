def sum_of_multiples(limit, multiples):
    s = set()
    for n in multiples:
        if n <= 0:
            continue
        x = 1
        while n*x < limit:
            s.add(n*x)
            x += 1

    return sum(s)
