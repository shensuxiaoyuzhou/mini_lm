import sys
from generate import make_sentence
start = input('请输入文字（两个字）').strip()
if len(start) != 2:
    print("请输入刚好两个字！")
    sys.exit()
num = input('请输入字数').strip()
if num == '':
    numm = 20
elif not num.isdigit():
    print('请输入正整数')
    sys.exit()
else:
    numm = int(num)    
sentence = make_sentence(start,numm)
if sentence  is None:
    print('这个字没有下文')
else:
    print(sentence)