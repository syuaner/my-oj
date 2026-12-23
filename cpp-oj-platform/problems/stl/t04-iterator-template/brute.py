def solve(text):
    lines = text.splitlines()
    n1, t1 = map(int, lines[0].split())
    arr1 = list(map(int, lines[1].split())) if n1 > 0 else []
    n2, t2 = map(int, lines[2].split())
    arr2 = list(map(int, lines[3].split())) if n2 > 0 else []
    s_raw, ch = lines[4].split()
    s = "" if s_raw == "-" else s_raw

    out = []
    out.append(str(arr1.index(t1) if t1 in arr1 else -1))
    out.append(" ".join(map(str, reversed(arr1))) if arr1 else "EMPTY")
    out.append(str(arr2.index(t2) if t2 in arr2 else -1))
    out.append(" ".join(map(str, reversed(arr2))) if arr2 else "EMPTY")
    out.append(str(s.find(ch)))
    out.append(s[::-1] if s else "EMPTY")
    return "\n".join(out) + "\n"
