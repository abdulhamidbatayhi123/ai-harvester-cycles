"""Heat-coupled gas-film model against ISO and B0. Plan: docs/heat/PLAN_heat_film_20261226.md
usage: python heat_film.py R2|R1            (writes results/heat/E_<rule>.npz and results/heat/summary_<rule>.json)
"""
import json, os, sys, time
import numpy as np
from concurrent.futures import ProcessPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
P8 = ["ROS-037", "ROS-039", "ROS-040", "MOF-303", "MIL-160", "CAU-10", "Al-fumarate", "Syloid"]
COMP = {"ROS-037": "ROS-037_composite", "ROS-039": "ROS-039_composite"}
C = np.geomspace(0.06, 1.5, 40)
A = np.array([0, .125, .25, .375, .5, .75, 1, 1.5])
R, Q = 8.314, 50e3
TK = {"27C": 300.15, "60C": 333.15}
LAM = {"27C": 0.0262, "60C": 0.0286}
STR = [(T, d) for T in ("27C", "60C") for d in ("ads", "des")]


def psat(T):
    t = T - 273.15
    return 611.21 * np.exp((18.678 - t / 234.5) * t / (257.14 + t))


def dif(T):
    return 1.87e-10 * T ** 2.072


def phi(T):
    f = lambda x: dif(x) * psat(x) / x
    return f(TK[T]) / f(300.15)


def beta1(T):
    """beta per % RH of the bed, for a = 1"""
    x = TK[T]
    return dif(x) / (R * x) * psat(x) / 100 * Q / (R * x * x) * Q / LAM[T]


def simulate(rh, w0, k, ab, xw, xr, dt):
    """rh (n,L); k, ab (P,1); returns w (P,n,L). xw, xr: isotherm points (uptake, RH)."""
    n, L = rh.shape
    lens = np.isfinite(rh).sum(1)
    out = np.full((k.shape[0], n, L), np.nan, np.float32)
    y = np.repeat(w0[None, :], k.shape[0], 0).astype(float)
    out[:, :, 0] = y

    def f(yy, rr, kk):
        b = np.interp(yy, xw, xr)
        return kk * (rr - b) / (1 + ab * b)
    for i in range(L - 1):
        s = np.flatnonzero(lens > i + 1)
        if not len(s):
            break
        r0, r1 = rh[s, i], rh[s, i + 1]
        rm, kk, y0 = .5 * (r0 + r1), k[:, s], y[:, s]
        k1 = f(y0, r0, kk); k2 = f(y0 + .5 * dt * k1, rm, kk)
        k3 = f(y0 + .5 * dt * k2, rm, kk); k4 = f(y0 + dt * k3, r1, kk)
        yn = y0 + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        eq = np.interp(r1, xr, xw)
        yn = np.clip(yn, np.minimum(y0, eq), np.maximum(y0, eq))      # never cross equilibrium
        y[:, s] = yn
        out[:, s, i + 1] = yn
    return out


def job(a):
    T, d, rh, w, m, xw, xr, dt = a
    n = np.isfinite(w).sum(1)
    dw = np.abs(w[np.arange(len(w)), n - 1] - w[:, 0])
    med = np.empty((len(A), len(C)))
    for i, aa in enumerate(A):
        k = (C[:, None] * phi(T)) / m[None, :]
        p = simulate(rh, w[:, 0], k, np.full((len(C), 1), aa * beta1(T)), xw, xr, dt)
        E = np.sqrt(np.nanmean((p - w[None]) ** 2, axis=2)) / dw[None]
        med[i] = np.median(E, axis=1)
    return med


def main():
    rule = sys.argv[1]
    from p4.dataset import build_groups
    from p4.segments import DT_MIN
    t0 = time.time()
    G = build_groups(os.path.join(ROOT, "data_derived", "bezrukov2023"), rule=rule)
    keys, jobs = [], []
    for g in G:
        for d, s in (("ads", 1), ("des", -1)):
            q = g["dir"] == s
            if q.any():
                keys.append((g["sorbent"], g["temp"], d))
                jobs.append((g["temp"], d, g["rh"][q], g["w"][q], g["m"][q], g["ads"].w, g["ads"].rh, DT_MIN))
    print("groups", len(jobs), "build s", round(time.time() - t0), flush=True)
    with ProcessPoolExecutor(int(os.environ.get("HEAT_WORKERS", "3"))) as ex:
        res = list(ex.map(job, jobs))
    M = dict(zip(keys, res))                                        # median E per (sorbent,T,dir): (a, C)
    os.makedirs(os.path.join(ROOT, "results", "heat"), exist_ok=True)
    np.savez(os.path.join(ROOT, "results", "heat", f"E_{rule}.npz"), C=C, A=A, **{"|".join(k): v for k, v in M.items()})
    out = {"rule": rule, "phi60": phi("60C"), "beta_per_RH": {T: beta1(T) for T in TK}, "folds": {}}
    for h in P8:
        held = {h, COMP.get(h)}
        tr = {k: v for k, v in M.items() if k[0] not in held}
        mean = lambda sel: np.mean([np.mean([v for k, v in tr.items() if k[1:] == s], 0) for s in sel], 0)
        te = lambda i, j, sel: float(np.mean([M[(h,) + s][i, j] for s in sel]))
        r = {}
        allm = mean(STR)
        i, j = np.unravel_index(allm.argmin(), allm.shape)
        r["HEAT"] = {"a": A[i], "C": C[j], "score": te(i, j, STR)}
        j = int(allm[0].argmin()); r["ISO"] = {"C": C[j], "score": te(0, j, STR)}
        ks = {s: int(mean([s])[0].argmin()) for s in STR}
        r["B0"] = {"k": {"|".join(s): C[v] * phi(s[0]) for s, v in ks.items()},
                   "score": float(np.mean([M[(h,) + s][0, v] for s, v in ks.items()]))}
        low, high = [s for s in STR if s[0] == "27C"], [s for s in STR if s[0] == "60C"]
        m27 = mean(low)
        i, j = np.unravel_index(m27.argmin(), m27.shape)
        r["T_HEAT"] = {"a": A[i], "C": C[j], "score60": te(i, j, high)}
        j = int(m27[0].argmin()); r["T_ISO"] = {"C": C[j], "score60": te(0, j, high)}
        r["B0_60"] = float(np.mean([M[(h,) + s][0, ks[s]] for s in high]))
        out["folds"][h] = r
    F = out["folds"].values()
    q = lambda a, b: [a_ / b_ for a_, b_ in zip(a, b)]
    out["ratio_HEAT_ISO"] = q([f["HEAT"]["score"] for f in F], [f["ISO"]["score"] for f in F])
    out["ratio_HEAT_B0"] = q([f["HEAT"]["score"] for f in F], [f["B0"]["score"] for f in F])
    out["ratio_T_HEAT_ISO"] = q([f["T_HEAT"]["score60"] for f in F], [f["T_ISO"]["score60"] for f in F])
    json.dump(out, open(os.path.join(ROOT, "results", "heat", f"summary_{rule}.json"), "w"), indent=1, default=float)
    for h, f in out["folds"].items():
        print(f"{h:12} HEAT {f['HEAT']['score']:.4f} (a={f['HEAT']['a']}, C={f['HEAT']['C']:.3f}) ISO {f['ISO']['score']:.4f} "
              f"B0 {f['B0']['score']:.4f} | 27->60: HEAT {f['T_HEAT']['score60']:.4f} (a={f['T_HEAT']['a']}) "
              f"ISO {f['T_ISO']['score60']:.4f} B0(fitted at 60) {f['B0_60']:.4f}")
    for k in ("ratio_HEAT_ISO", "ratio_HEAT_B0", "ratio_T_HEAT_ISO"):
        print(k, np.round(out[k], 3), "median", round(float(np.median(out[k])), 3))
    print("total s", round(time.time() - t0))


if __name__ == "__main__":
    main()
