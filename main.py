import os

# Byte translation: wall -> 0, open/start/exit -> 1.
TABLE = bytes(1 if i in b".SE" else 0 for i in range(256))


def solve(block):
    rows = block.split(b"\n")
    while rows and not rows[-1]:
        rows.pop()
    if not rows:
        return None
    cols = len(rows[0])
    stride = cols + 1  # row length plus its newline, in the raw block
    sr, sc = divmod(block.find(b"S"), stride)
    er, ec = divmod(block.find(b"E"), stride)
    if b"#" not in block:
        return abs(sr - er) + abs(sc - ec)
    width = cols + 2
    wall_row = bytes(width)
    parts = [wall_row]
    for row in rows:
        parts.append(b"\x00" + row.translate(TABLE) + b"\x00")
    parts.append(wall_row)
    grid = bytearray(b"".join(parts))
    start = (sr + 1) * width + sc + 1
    goal = (er + 1) * width + ec + 1
    # Bidirectional breadth-first search, one whole level at a time,
    # always widening the smaller frontier. Cell states in grid:
    # 0 wall, 1 open, 2 reached from S, 3 reached from E. dist holds
    # the exact distance from whichever side reached the cell, so a
    # meeting edge gives an exact path length; the search stops once
    # the two frontier depths cannot beat the best meeting found.
    dist = [-1] * len(grid)
    grid[start] = 2
    grid[goal] = 3
    dist[start] = 0
    dist[goal] = 0
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0
    best = -1
    w = width
    while front_a and front_b:
        if best >= 0 and dist_a + dist_b + 1 >= best:
            break
        if len(front_a) <= len(front_b):
            nxt = []
            append = nxt.append
            nd = dist_a + 1
            for cell in front_a:
                for nb in (cell - w, cell + w, cell - 1, cell + 1):
                    state = grid[nb]
                    if state == 1:
                        grid[nb] = 2
                        dist[nb] = nd
                        append(nb)
                    elif state == 3:
                        cand = nd + dist[nb]
                        if best < 0 or cand < best:
                            best = cand
            front_a = nxt
            dist_a = nd
        else:
            nxt = []
            append = nxt.append
            nd = dist_b + 1
            for cell in front_b:
                for nb in (cell - w, cell + w, cell - 1, cell + 1):
                    state = grid[nb]
                    if state == 1:
                        grid[nb] = 3
                        dist[nb] = nd
                        append(nb)
                    elif state == 2:
                        cand = nd + dist[nb]
                        if best < 0 or cand < best:
                            best = cand
            front_b = nxt
            dist_b = nd
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = []
    for block in data.split(b"\n\n"):
        if block.strip():
            answers.append(str(solve(block)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
