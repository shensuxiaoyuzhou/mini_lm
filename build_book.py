from collections import defaultdict
from load_text import text
import jieba
book = defaultdict(dict)
words = jieba.lcut(text)
for i in range(len(words)-1):
    now1 = words[i]
    nxt = words[i+1]
    if now1 in '\n\u3000 ' or nxt in '\n\u3000 ':
        continue
    key = now1 
    if nxt in book[key]:
        book[key][nxt] += 1
    else:
        book[key][nxt] = 1