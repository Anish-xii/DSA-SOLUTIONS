BANDS = [
    "black", "brown", "red", "orange", "yellow",
    "green", "blue", "violet", "grey", "white"
]

TOLERANCE = {
    "grey": "0.05",
    "violet": "0.1",
    "blue": "0.25",
    "green": "0.5",
    "brown": "1",
    "red": "2",
    "gold": "5",
    "silver": "10"
}

def resistor_label(colors):
    if len(colors) == 1:
        return "0 ohms"

    tolerance = TOLERANCE[colors[-1]]

    if len(colors) == 4:
        digits = 2
        multiplier = BANDS.index(colors[2])
    else:
        digits = 3
        multiplier = BANDS.index(colors[3])

    result = 0

    for i in range(digits):
        result = result * 10 + BANDS.index(colors[i])

    num = result * (10 ** multiplier)

    if num >= 1_000_000:
        value = num / 1_000_000
        unit = "megaohms"
    elif num >= 1_000:
        value = num / 1_000
        unit = "kiloohms"
    else:
        value = num
        unit = "ohms"

    return f"{value:g} {unit} ±{tolerance}%"
