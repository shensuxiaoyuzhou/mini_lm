from collections import defaultdict
from load_text import text
book = defaultdict(dict)
for i in range(len(text)-2):
    now1 = text[i]
    now2 = text[i+1]
    nxt = text[i+2]
    if now1 in '\n\u3000 ' or now2 in '\n\u3000 ' or nxt in '\n\u3000 ':
        continue
    key = now1 + now2
    if nxt in book[key]:
        book[key][nxt] += 1
    else:
        book[key][nxt] = 1