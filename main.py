import sys
from generate import make_sentence
start = input('请输入一个词').strip()
if start == '':
    print('请输入内容！')
    sys.exit()
num = input('请输入词数').strip()
if num == '':
    numm = 20
elif not num.isdigit():
    print('请输入正整数')
    sys.exit()
else:
    numm = int(num)    
sentence = make_sentence(start,numm)
if sentence  is None:
    print('这个词没有下文')
else:
    print(sentence)