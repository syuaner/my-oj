def solve(text):
    # 输入文件里最后一行可能没有换行符；去掉行末换行后计字节数
    line = text.split("\n")[0] if "\n" in text else text
    return "%d\n" % len(line)
