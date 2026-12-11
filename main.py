import os
import bisect

_LIM = 2000000


def _frontier(part):
    pairs = [(0, 0)]
    for w, v in part:
        pairs += [(pw + w, pv + v) for pw, pv in pairs]
    pairs.sort()
    fw = []
    fv = []
    best = -1
    for w, v in pairs:
        if v > best:
            best = v
            fw.append(w)
            fv.append(v)
    return fw, fv


def _mitm(items, W):
    h = len(items) >> 1
    fa, va = _frontier(items[:h])
    fb, vb = _frontier(items[h:])
    ans = 0
    br = bisect.bisect_right
    for w, v in zip(fa, va):
        rem = W - w
        if rem < 0:
            break
        i = br(fb, rem) - 1
        if i >= 0:
            s = v + vb[i]
            if s > ans:
                ans = s
    return ans


def _capdp(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        src = [x + v for x in dp[:-w]]
        dp[w:] = map(max, dp[w:], src)
    return dp[W]


def _valdp(items, sv, W):
    INF = W + 1
    dp = [0] + [INF] * sv
    for w, v in items:
        src = [x + w for x in dp[:sv + 1 - v]]
        dp[v:] = map(min, dp[v:], src)
    s = sv
    while dp[s] > W:
        s -= 1
    return s


def main():
    idir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    odir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(idir) if f.endswith(".in")][0]
    with open(os.path.join(idir, name), "rb") as f:
        tok = f.read().split()
    out = open(os.path.join(odir, name[:-3] + ".out"), "w")
    pos = 1
    T = int(tok[0])
    write = out.write
    for _ in range(T):
        N = int(tok[pos])
        W = int(tok[pos + 1])
        pos += 2
        items = []
        app = items.append
        end = pos + 2 * N
        while pos < end:
            w = int(tok[pos])
            v = int(tok[pos + 1])
            pos += 2
            if w <= W and v:
                app((w, v))
        n = len(items)
        if n == 0:
            write("0\n")
            continue
        sw = 0
        sv = 0
        for w, v in items:
            sw += w
            sv += v
        if sw <= W:
            write(str(sv) + "\n")
            continue
        cost_cap = n * W
        cost_val = n * sv
        if n <= 30:
            best_cost = 1 << ((n + 1) >> 1)
            kind = 0
        else:
            best_cost = None
            kind = -1
        if cost_cap <= _LIM and (best_cost is None or cost_cap < best_cost):
            best_cost = cost_cap
            kind = 1
        if cost_val <= _LIM and (best_cost is None or cost_val < best_cost):
            kind = 2
        if kind == 0:
            ans = _mitm(items, W)
        elif kind == 1:
            ans = _capdp(items, W)
        elif kind == 2:
            ans = _valdp(items, sv, W)
        else:
            ans = sv
        write(str(ans) + "\n")
    out.close()


main()
