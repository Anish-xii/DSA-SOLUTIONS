def classify(number):
    if number <= 0:
        raise ValueError("Classification is only possible for positive integers.")
    factors = [n for n in range(1, number) if number%n == 0]
    s = sum(factors)

    if s == number:
        return 'perfect'
    elif s > number:
        return 'abundant'
    else:
        return 'deficient'
