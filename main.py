import os

HASH = 35
START = 83
EXIT = 69


def solve_one(tokens, pos, rows, cols):
    width = cols + 2
    size = (rows + 2) * width
    grid = bytearray(b"#" * size)
    dist = [-1] * size
    start = -1
    goal = -1
    for r in range(rows):
        row = tokens[pos]
        pos += 1
        base = (r + 1) * width + 1
        grid[base:base + cols] = row
        s = row.find(START)
        if s >= 0:
            start = base + s
        e = row.find(EXIT)
        if e >= 0:
            goal = base + e
    dist[start] = 0
    queue = [start]
    head = 0
    while head < len(queue):
        cur = queue[head]
        head += 1
        nd = dist[cur] + 1
        n = cur - 1
        if dist[n] == -1 and grid[n] != HASH:
            if n == goal:
                return nd, pos
            dist[n] = nd
            queue.append(n)
        n = cur + 1
        if dist[n] == -1 and grid[n] != HASH:
            if n == goal:
                return nd, pos
            dist[n] = nd
            queue.append(n)
        n = cur - width
        if dist[n] == -1 and grid[n] != HASH:
            if n == goal:
                return nd, pos
            dist[n] = nd
            queue.append(n)
        n = cur + width
        if dist[n] == -1 and grid[n] != HASH:
            if n == goal:
                return nd, pos
            dist[n] = nd
            queue.append(n)
    return -1, pos


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(input_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(input_dir, name), "rb") as f:
        data = f.read()
    tokens = data.split()
    total = int(tokens[0])
    pos = 1
    answers = []
    for _ in range(total):
        rows = int(tokens[pos])
        cols = int(tokens[pos + 1])
        pos += 2
        answer, pos = solve_one(tokens, pos, rows, cols)
        answers.append(str(answer))
    out_name = name[:-3] + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as f:
        f.write("\n".join(answers).encode("ascii"))
        f.write(b"\n")


if __name__ == "__main__":
    main()
