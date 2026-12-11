def find_anagrams(word, candidates):
    result = []

    for w in candidates:
        if w.lower() != word.lower() and sorted(w.lower()) == sorted(word.lower()):
            result.append(w)

    return result
    
