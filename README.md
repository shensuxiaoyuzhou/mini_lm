这是什么：用「上一个词接下一个词」造句的小程序，V2.0。
怎么跑：在 mini_lm 文件夹里执行 python main.py。
输入什么：第一行输一个词；第二行输词数，直接回车默认 20。
输出什么：一句话；查不到下文会提示。
load_text.py：读 text.txt 那段（含「文件没找到」检查）→ 这个文件里有个 text，装着整本书。
build_book.py：把整篇切成词、建词级账本那段 → 这个文件里有个 book（词 → 下一个词和次数）和 words（jieba 切出来的词表）。
generate.py：make_sentence 那段。
main.py：问「请输入一个词」「请输入词数」，判断、调用、打印那段。
依赖：jieba（pip install jieba）；text.txt 在 F:\py\2\text.txt，路径写死。
