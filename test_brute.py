import random
import subprocess
import os
import sys
import bisect

random.seed(42)


def enum_half(part):
    m = len(part)
    out = []
    for mask in range(1 << m):
        tw = 0
        tv = 0
        for i in range(m):
            if mask >> i & 1:
                tw += part[i][0]
                tv += part[i][1]
        out.append((tw, tv))
    out.sort()
    fw = []
    fv = []
    best = -1
    for w, v in out:
        if v > best:
            best = v
            fw.append(w)
            fv.append(v)
    return fw, fv


def brute(items, W):
    usable = [(w, v) for w, v in items if w <= W and v]
    n = len(usable)
    sw = sum(w for w, v in usable)
    sv = sum(v for w, v in usable)
    if sw <= W:
        return sv
    if n <= 20 and n * 20 <= (1 << n):
        best = 0
        for mask in range(1 << n):
            tw = 0
            tv = 0
            for i in range(n):
                if mask >> i & 1:
                    tw += usable[i][0]
                    if tw > W:
                        break
                    tv += usable[i][1]
            else:
                if tv > best:
                    best = tv
        return best
    if W <= 100000:
        dp = [0] * (W + 1)
        for w, v in usable:
            for x in range(W, w - 1, -1):
                t = dp[x - w] + v
                if t > dp[x]:
                    dp[x] = t
        return max(dp)
    if sv <= 100000:
        INF = W + 1
        dp = [0] + [INF] * sv
        for w, v in usable:
            for s in range(sv, v - 1, -1):
                t = dp[s - v] + w
                if t < dp[s]:
                    dp[s] = t
        s = sv
        while dp[s] > W:
            s -= 1
        return s
    # textbook meet in the middle
    h = n // 2
    fa, va = enum_half(usable[:h])
    fb, vb = enum_half(usable[h:])
    ans = 0
    for w, v in zip(fa, va):
        if w > W:
            break
        i = bisect.bisect_right(fb, W - w) - 1
        if i >= 0 and v + vb[i] > ans:
            ans = v + vb[i]
    return ans


cases = []
for _ in range(300):
    N = random.randint(0, 12)
    W = random.randint(0, 60)
    items = [(random.randint(1, 40), random.randint(0, 100)) for _ in range(N)]
    cases.append((N, W, items))
cases.append((0, 0, []))
cases.append((0, 5, []))
cases.append((3, 0, [(1, 5), (2, 6), (2, 3)]))
cases.append((2, 4, [(5, 10), (9, 20)]))
cases.append((1, 7, [(7, 13)]))
cases.append((4, 8, [(3, 6), (2, 0), (3, 0), (1, 0)]))
cases.append((4, 1000000000000000000, [(1000000000000, 1000000000), (999999999999, 999999999), (1, 0), (77, 5)]))
cases.append((5, 2500000000000, [(1000000000000, 3), (1000000000000, 2), (700000000000, 2), (800000000000, 1), (600000000000, 1)]))
for _ in range(100):
    N = random.randint(13, 20)
    W = random.randint(1, 2000)
    items = [(random.randint(1, 500), random.randint(0, 100)) for _ in range(N)]
    cases.append((N, W, items))
for _ in range(50):
    N = random.randint(5, 60)
    W = random.randint(1, 10**12)
    items = [(random.randint(1, 10**12), random.randint(0, 10)) for _ in range(N)]
    cases.append((N, W, items))
for _ in range(30):
    N = random.randint(21, 30)
    W = random.randint(1, 10**15)
    items = [(random.randint(1, 10**12), random.randint(0, 10**9)) for _ in range(N)]
    cases.append((N, W, items))
for _ in range(30):
    N = random.randint(31, 300)
    W = random.randint(1, 10**18)
    items = [(random.randint(1, 10**12), random.randint(0, 10**9)) for _ in range(N)]
    cases.append((N, W, items))

os.makedirs("/tmp/kbt/in", exist_ok=True)
os.makedirs("/tmp/kbt/out", exist_ok=True)
with open("/tmp/kbt/in/t.in", "w") as f:
    f.write(str(len(cases)) + "\n")
    for N, W, items in cases:
        f.write(f"{N} {W}\n")
        for w, v in items:
            f.write(f"{w} {v}\n")

env = dict(os.environ, MAKEFUN_INPUT_DIR="/tmp/kbt/in", MAKEFUN_OUTPUT_DIR="/tmp/kbt/out")
subprocess.run([sys.executable, "main.py"], env=env, check=True)
with open("/tmp/kbt/out/t.out") as f:
    got = [int(x) for x in f.read().split()]

bad = 0
for i, ((N, W, items), g) in enumerate(zip(cases, got)):
    b = brute(items, W)
    if b != g:
        bad += 1
        print(f"MISMATCH case {i}: N={N} W={W} got={g} want={b}")
        if bad > 5:
            break
print("FAIL" if bad else f"OK: {len(cases)} cases")
