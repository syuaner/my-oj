def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    out = [str(bin(int(x) & 0xFFFFFFFF).count("1")) for x in lines[1:1 + n]]
    return "\n".join(out) + "\n"
