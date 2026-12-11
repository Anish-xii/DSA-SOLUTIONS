def response(hey_bob):
    s = hey_bob.strip()

    if not s:
        return "Fine. Be that way!"

    is_question = s.endswith("?")
    is_shouting = s.isupper()

    if is_shouting and is_question:
        return "Calm down, I know what I'm doing!"
    elif is_shouting:
        return "Whoa, chill out!"
    elif is_question:
        return "Sure."
    else:
        return "Whatever."