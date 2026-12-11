BANDS = [
    "black", "brown", "red", "orange", "yellow",
    "green", "blue", "violet", "grey", "white"
]
def value(colors):
    res = 0
    for i in range(min(len(colors), 2)):
        res = res*10 + BANDS.index(colors[i])

    return res
