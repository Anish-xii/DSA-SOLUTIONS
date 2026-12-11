BANDS = [
    "black", "brown", "red", "orange", "yellow",
    "green", "blue", "violet", "grey", "white"
]

def label(colors):
    result = 0
    for i in range(min(len(colors), 2)):
        result = result * 10 + BANDS.index(colors[i])
        
    zero = BANDS.index(colors[2])
    num = result * (10 ** zero)
    
    if num >= 1_000_000_000:
        return str(num // 1_000_000_000) + ' gigaohms'
    elif num >= 1_000_000:
        return str(num // 1_000_000) + ' megaohms'
    elif num >= 1_000:
        return str(num // 1_000) + ' kiloohms'
    else:
        return str(num) + ' ohms'