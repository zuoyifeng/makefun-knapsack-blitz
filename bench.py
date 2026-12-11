import random
import subprocess
import os
import sys
import time

random.seed(7)
os.makedirs("/tmp/kbench/in", exist_ok=True)
os.makedirs("/tmp/kbench/out", exist_ok=True)

tests = {}

# f02-like: 1500 small cases
cases = []
for _ in range(1500):
    N = random.randint(1, 12)
    W = random.randint(0, 60)
    items = [(random.randint(1, 40), random.randint(0, 100)) for _ in range(N)]
    cases.append((N, W, items))
tests["f02_small"] = cases

# f07-like: N=150 W=8000
cases = []
N, W = 150, 8000
items = [(random.randint(1, 4000), 0) for _ in range(N)]
items = [(w, w + 800 + random.randint(-5, 5)) for w, _ in items]
cases.append((N, W, items))
tests["f07_w8000"] = cases

# f08-like: N=20000 W=60
cases = []
N, W = 20000, 60
items = [(random.randint(1, 60), random.randint(1, 10**9)) for _ in range(N)]
cases.append((N, W, items))
tests["f08_w60"] = cases

# f04-like: N=20000 W=4000, only 250 usable
cases = []
N, W = 20000, 4000
items = [(random.randint(4001, 10**12), random.randint(1, 10**9)) for _ in range(N - 250)]
items += [(random.randint(1, 4000), random.randint(1, 10**9)) for _ in range(250)]
cases.append((N, W, items))
tests["f04_w4000"] = cases

# f09-like: 20 cases N 80-120 W 500-800
cases = []
for _ in range(20):
    N = random.randint(80, 120)
    W = random.randint(500, 800)
    items = [(random.randint(1, W // 2), random.randint(1, 10**6)) for _ in range(N)]
    cases.append((N, W, items))
tests["f09_mid"] = cases

# f06-like: meet in the middle N=26,28,30
cases = []
for N in (26, 28, 30):
    items = [(random.randint(10**11, 10**12), random.randint(10**8, 10**9)) for _ in range(N)]
    W = int(sum(w for w, _ in items) * random.uniform(0.4, 0.6))
    cases.append((N, W, items))
tests["f06_mitm"] = cases

# f10-like: N=500, values 1-4
cases = []
for _ in range(2):
    N = 500
    items = [(random.randint(10**9, 10**12), random.randint(1, 4)) for _ in range(N)]
    W = int(sum(w for w, _ in items) * 0.3)
    cases.append((N, W, items))
tests["f10_val"] = cases

# f03-like: 3 cases 15000 items all-fit
cases = []
items = [(random.randint(1, 10**12), random.randint(1, 10**9)) for _ in range(15000)]
cases.append((len(items), sum(w for w, _ in items), items))
items = [(random.randint(1, 10**12), random.randint(1, 10**9)) for _ in range(15000)]
cases.append((len(items), 10**18, items))
items = [(random.randint(1, 10**12), random.randint(1, 10**9)) for _ in range(15000)]
for _ in range(5000):
    items[random.randrange(len(items))] = (random.randint(10**12 + 1, 2 * 10**12), random.randint(1, 10**9))
W = 9 * 10**11
cases.append((len(items), W, items))
tests["f03_allfit"] = cases

# f05-like: 40 mixed cases
cases = []
for _ in range(10):
    N = random.randint(40, 80)
    W = random.randint(200, 500)
    items = [(random.randint(1, W), random.randint(1, 10**6)) for _ in range(N)]
    cases.append((N, W, items))
for _ in range(10):
    N = random.randint(40, 80)
    W = random.randint(10**11, 10**12)
    items = [(random.randint(10**8, 10**12), random.randint(0, 10)) for _ in range(N)]
    cases.append((N, W, items))
for _ in range(10):
    N = random.randint(12, 26)
    W = random.randint(10**11, 10**12)
    items = [(random.randint(10**8, 10**12), random.randint(0, 10**9)) for _ in range(N)]
    cases.append((N, W, items))
for _ in range(10):
    N = random.randint(50, 300)
    items = [(random.randint(1, 10**12), random.randint(1, 10**9)) for _ in range(N)]
    cases.append((N, 10**18, items))
tests["f05_mix"] = cases

env = dict(os.environ, MAKEFUN_INPUT_DIR="/tmp/kbench/in", MAKEFUN_OUTPUT_DIR="/tmp/kbench/out")
for name, cases in tests.items():
    with open(f"/tmp/kbench/in/{name}.in", "w") as f:
        f.write(str(len(cases)) + "\n")
        for N, W, items in cases:
            f.write(f"{N} {W}\n")
            for w, v in items:
                f.write(f"{w} {v}\n")
    t0 = time.perf_counter()
    subprocess.run([sys.executable, "main.py"], env=env, check=True)
    dt = time.perf_counter() - t0
    print(f"{name:12s} {dt*1000:8.1f} ms")
