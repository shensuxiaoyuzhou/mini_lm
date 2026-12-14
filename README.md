这是什么：用「两个字接下一个字」造句的小程序，V1.0。
怎么跑：在 mini_lm 文件夹里执行 python main.py。
输入什么：第一行两个字；第二行字数，直接回车默认 20。
输出什么：一句话；查不到下文会提示。
load_text.py：读 text.txt 那段（含「文件没找到」检查）→ 这个文件里有个 text，装着整本书。
build_book.py：建账本那段 → 这个文件里有个 book。
generate.py：make_sentence那段。
main.py：问「请输入文字」「请输入字数」，判断、调用、打印那段。
依赖：text.txt 在 F:\py\2\text.txt，路径写死。