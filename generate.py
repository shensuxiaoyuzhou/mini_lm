import random
from build_book import book
def make_sentence(start_str, length=20):
    res = [start_str[0],start_str[1]]
    current_key = start_str
    if current_key not in book:
        return None
    for _ in range(length-2):
        candidate = book.get(current_key,None)
        if not candidate:
            break
        pool = []
        for ch,num in candidate.items():
            pool += [ch]*num
        next_char = random.choice(pool)
        res.append(next_char)
        current_key = current_key[1] + next_char
    return''.join(res)