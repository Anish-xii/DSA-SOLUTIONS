def line_up(name, number):
    suf = 'th'
    
    if number % 100 not in (11, 12, 13):
        if number % 10 == 1:
            suf = 'st'
        elif number % 10 == 2:
            suf = 'nd'
        elif number % 10 == 3:
            suf = 'rd'
            
    return f"{name}, you are the {number}{suf} customer we serve today. Thank you!"
