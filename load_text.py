import os
import sys
if not os.path.exists(r'F:\py\2\text.txt'):
    print('未找到文件')
    sys.exit()
else:
    with open(r'F:\py\2\text.txt','r',encoding='UTF-8')as f:
        text = f.read()