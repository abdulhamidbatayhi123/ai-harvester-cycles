"""Figure 6 of the main text (EXPLORATORY; Supplementary Fig. S1 until v1.1.1): each sorbent's own rate constant (in-sample metric fit, R2,
results/prefreeze/reproduce_b0.json) against its half-loading humidity RH50 (results/rh50.json), per temperature and
direction, with the Spearman rank correlation over the eight parent sorbents and its exact p
(results/exploratory/rh50_vs_k.json, audit/exploratory_rh50_vs_k.py). Composites shown as open markers, not counted.

usage: python -I figures/fig_s1_rh50_k.py results/exploratory/rh50_vs_k.json figures/out/fig_rh50_k
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from p4 import figstyle as fs  # noqa: E402

import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import MultipleLocator  # noqa: E402

TITLE = {"27C|ads": "27 °C, uptake", "27C|des": "27 °C, release", "60C|ads": "60 °C, uptake", "60C|des": "60 °C, release"}


def main():
    src, stem = sys.argv[1:3]
    d = json.load(open(src, encoding="utf-8"))["strata"]
    fs.apply()
    fig, axes = plt.subplots(2, 2, figsize=(120 * fs.MM, 100 * fs.MM))
    axes = axes.ravel()
    for ax, key, letter in zip(axes, TITLE, "abcd"):
        st = d[key]
        for s, (x, y) in st["points"].items():
            comp = s.endswith("_composite")
            ax.plot(x, y, ls="none", marker="o", ms=3.2, mec=fs.OI["dark"], gid=f"own k {s} {key}",
                    mfc="white" if comp else fs.OI["dark"])
        rho = f"{st['rho']:.2f}".replace("-", "−")
        ax.set_title(f"{TITLE[key]}; ρ = {rho}, p = {st['p_exact']:.3f}", fontsize=fs.SMALL_PT)
        ax.set_xlabel("RH50 (% RH)")
        ax.xaxis.set_major_locator(MultipleLocator(5))   # same ticks in every panel
        fs.letter(ax, letter, x=-0.28, y=1.06)
    for a in (axes[0], axes[2]):
        a.set_ylabel("Own k″" + chr(10) + "(wt% mg/min per % RH)")
    fig.subplots_adjust(left=0.14, right=0.98, bottom=0.10, top=0.92, wspace=0.40, hspace=0.55)
    fs.save(fig, stem, inputs=[src])


if __name__ == "__main__":
    main()
