def distance(strand_a, strand_b):
    if len(strand_a) != len(strand_b):
        raise ValueError("Strands must be of equal length.")
        
    l = len(strand_b)
    d = 0
    for i in range(l):
        if strand_a[i] != strand_b[i]:
            d += 1

    return d
