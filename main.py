import os


def solve(chunk):
    nl = chunk.find(b"\n")
    c = len(chunk) if nl < 0 else nl
    stride = c + 1
    s = chunk.find(b"S")
    e = chunk.find(b"E")
    if chunk.count(b"#") == 0:
        sr, sc = divmod(s, stride)
        er, ec = divmod(e, stride)
        return abs(sr - er) + abs(sc - ec)
    pad = b"#" * c + b"\n"
    g = bytearray(pad)
    g += chunk
    g += b"\n"
    g += pad
    s += stride
    e += stride
    g[s] = 1
    g[e] = 2
    ff = [s]
    bf = [e]
    fn = []
    bn = []
    df = 0
    db = 0
    ns = -stride
    while ff and bf:
        lf = len(ff)
        lb = len(bf)
        if lf < lb or (lf == lb and df <= db):
            cur, nxt, mark, opp = ff, fn, 1, 2
            forward = True
        else:
            cur, nxt, mark, opp = bf, bn, 2, 1
            forward = False
        ap = nxt.append
        for x in cur:
            y = x + 1
            v = g[y]
            if v == 46:
                g[y] = mark
                ap(y)
            elif v == opp:
                return df + db + 1
            y = x - 1
            v = g[y]
            if v == 46:
                g[y] = mark
                ap(y)
            elif v == opp:
                return df + db + 1
            y = x + stride
            v = g[y]
            if v == 46:
                g[y] = mark
                ap(y)
            elif v == opp:
                return df + db + 1
            y = x + ns
            v = g[y]
            if v == 46:
                g[y] = mark
                ap(y)
            elif v == opp:
                return df + db + 1
        cur.clear()
        if forward:
            ff, fn = nxt, cur
            df += 1
        else:
            bf, bn = nxt, cur
            db += 1
    return -1


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = ""
    for name in os.listdir(indir):
        if name.endswith(".in"):
            break
    with open(os.path.join(indir, name), "rb") as f:
        data = f.read()
    if data.endswith(b"\n"):
        data = data[:-1]
    answers = [str(solve(chunk)) for chunk in data.split(b"\n\n")]
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, name[:-3] + ".out"), "wb") as f:
        f.write(("\n".join(answers) + "\n").encode())


main()
