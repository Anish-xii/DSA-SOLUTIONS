actions = {0:'wink', 1:'double blink', 2:'close your eyes', 3:'jump'}
def commands(binary_str):
    reverse = False
    if len(binary_str) == 5:
        if binary_str[0] == '1':
            reverse = True

    res = []
    for i, n in enumerate(reversed(binary_str[-4:])):
        if n == '1':
            res.append(actions[i])

    return res[::-1] if reverse else res
        
