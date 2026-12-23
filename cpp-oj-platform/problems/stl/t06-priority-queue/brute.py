import heapq


def solve(text):
    lines = text.strip().splitlines()
    arr = list(map(int, lines[1].split()))
    heapq.heapify(arr)
    cost = 0
    while len(arr) > 1:
        a = heapq.heappop(arr)
        b = heapq.heappop(arr)
        s = a + b
        cost += s
        heapq.heappush(arr, s)
    return f"{cost}\n"
