import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
rng = np.random.default_rng(20261218)
T, X0, WIN = 1400, 200, 1800
Wd = WIN + T + 2*X0
w = (rng.random((T+1, Wd)) < 0.5).astype(np.int32)   # Bernoulli(1/2) vertex weights
H = np.empty((T+1, Wd), dtype=np.int64); H[0] = w[0]
pred_vert = np.zeros((T+1, Wd), dtype=bool)  # True: predecessor (i,t-1); False: (i-1,t-1)
NEG = -10**12
for t in range(1, T+1):
    stay = H[t-1]; left = np.concatenate(([NEG], H[t-1][:-1]))
    pv = stay >= left                 # ties -> larger station (rightmost rule)
    pred_vert[t] = pv
    H[t] = w[t] + np.where(pv, stay, left)
# trace geodesics back from every station of the top row inside the window
top = np.arange(T//2 + X0, T//2 + X0 + WIN)
cnt = {}
for i0 in top:
    i = i0
    for t in range(T, 0, -1):
        j = i if pred_vert[t, i] else i-1
        cnt[(t, i)] = cnt.get((t, i), 0)  # ensure key
        key = (t, i, j)
        cnt[key] = cnt.get(key, 0) + 1
        i = j
segs, lw = [], []
for k, c in cnt.items():
    if len(k) != 3: continue
    t, i, j = k
    x1, x0 = i - t/2, j - (t-1)/2
    segs.append([(x0, t-1), (x1, t)]); lw.append(c)
lw = np.array(lw, float)
width = 0.06 + 2.2*(lw/lw.max())**0.55
alpha = np.clip(0.35 + 0.65*(lw/lw.max())**0.3, 0, 1)
col = np.zeros((len(lw), 4)); col[:, :3] = (0x11/255, 0x55/255, 0x68/255); col[:, 3] = alpha
fig = plt.figure(figsize=(6.5, 1.85))
ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off")
ax.add_collection(LineCollection(segs, linewidths=width, colors=col, capstyle="round"))
ax.set_xlim(X0 + 30, X0 + WIN - 30); ax.set_ylim(0, T)
import os; fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "geodesics.png"), dpi=400)
print(len(segs), lw.max())
