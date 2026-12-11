def to_rna(dna_strand):
    s = ''
    for c in dna_strand:
        if c == 'G':
            s+='C'
        elif c == 'C':
            s += 'G'
        elif c == 'T':
            s += 'A'
        else:
            s += 'U'
    return s
