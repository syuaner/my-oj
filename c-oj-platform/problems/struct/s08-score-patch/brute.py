def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    students = []
    for i in range(1, n + 1):
        sid, name, score = lines[i].split()
        students.append([int(sid), name, int(score)])
    m = int(lines[n + 1])
    out = []
    idx_by_id = {s[0]: k for k, s in enumerate(students)}
    for i in range(m):
        parts = lines[n + 2 + i].split()
        if parts[0] == "U":
            students[idx_by_id[int(parts[1])]][2] = int(parts[2])
        else:
            out.append(str(students[idx_by_id[int(parts[1])]][2]))
    total = sum(s[2] for s in students)
    out.append("%.2f" % (total / n))
    best = min(students, key=lambda s: (-s[2], s[0]))
    out.append(best[1])
    return "\n".join(out) + "\n"
