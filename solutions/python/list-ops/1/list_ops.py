def append(list1, list2):
    res = []
    for n in list1:
        res += [n]
    for n in list2:
        res += [n]
    return res


def concat(lists):
    res = []
    for l in lists:
        for n in l:
            res += [n]
    return res


def filter(function, list):
    res = []
    for n in list:
        if function(n):
            res += [n]
    return res


def length(list):
    l = 0
    for i in list:
        l += 1
    return l


def map(function, list):
    res = []
    for n in list:
        res += [function(n)]
    return res


def foldl(function, lst, initial):
    result = initial
    for item in lst:
        result = function(result, item)
    return result


def foldr(function, lst, initial):
    result = initial
    for item in reversed(lst):
        result = function(result, item)
    return result


def reverse(lst):
    result = []
    for item in lst:
        result = [item] + result
    return result