def equilateral(sides):
    a,b,c = sides
    if min(sides) <= 0:
        return False
    if a+b>c and b+c>a and a+c>b:
        return a==b==c


def isosceles(sides):
    a,b,c = sides
    if min(sides) <= 0:
        return False
    if a+b>c and b+c>a and a+c>b:
        return a==b or b==c or c==a
    return False

def scalene(sides):
    a,b, c = sides
    if min(sides) <= 0:
        return False
    if a+b>c and b+c>a and a+c>b:
        return a!=b and b!=c and c!=a
    return False
