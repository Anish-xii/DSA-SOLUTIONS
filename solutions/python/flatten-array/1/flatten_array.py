def flatten(iterable):
    res = []

    for a in iterable:
        if type(a) == list:
            res.extend(flatten(a))
        elif a is not None:
            res.append(a)

    return res
