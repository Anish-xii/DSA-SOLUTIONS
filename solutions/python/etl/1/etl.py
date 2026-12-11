def transform(legacy_data):
    d = {}

    for k, l in legacy_data.items():
        for v in l:
            d[v.lower()] = k

    return d
