"""Graphical abstract for Applied Thermal Engineering (landscape, at least 1328 px wide, readable at 13 cm width;
guide for authors read live 2026-12-13): the relative improvement r of the isotherm-predicted rate constant (B2) over the shared one (B0) for each
held-out sorbent, under both dry-mass rules, against the 10 % practical margin. Same data as Fig. 5a.

usage: python -I figures/fig_toc.py results/confirm_R2/decide.json results/confirm_R1/decide.json figures/out/fig_toc
"""
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from p4 import figstyle as fs  # noqa: E402

import matplotlib.pyplot as plt  # noqa: E402

ORDER = ["MOF-303", "MIL-160", "CAU-10", "Al-fumarate", "ROS-039", "ROS-040", "ROS-037", "Syloid"]


def main():
    d2, d1 = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:3])
    stem = sys.argv[3]
    fs.apply()
    fig = plt.figure(figsize=(130 * fs.MM, 62 * fs.MM))
    ax = fig.add_axes([0.53, 0.27, 0.44, 0.66])
    col = fs.OI["blue"]
    ys = []
    for dec, mk, dx in ((d2, "o", -0.15), (d1, "s", 0.15)):
        for i, s in enumerate(ORDER):
            r = 100 * dec["folds"][f"LOSO:{s}|B2"]["r_fold"]
            ys.append(r)
            ax.plot(i + dx, r, ls="none", marker=mk, ms=4, mec=col, mfc="white", mew=0.8,
                    gid=f"r (%) {'R2' if dec is d2 else 'R1'} {s}")
    ax.axhline(0, color=fs.OI["grey"], lw=0.6)
    ax.axhline(10, color=fs.OI["dark"], lw=0.8, ls="--")
    ax.text(7.4, 10.8, "10 % practical margin", fontsize=fs.BODY_PT, ha="right", va="bottom")
    ax.set_xticks(range(len(ORDER)))
    ax.set_xticklabels(ORDER, rotation=40, ha="right", fontsize=fs.BODY_PT)
    ax.tick_params(axis="y", labelsize=fs.BODY_PT)
    ax.set_ylabel("Error reduction vs shared k\u2033 (%)", fontsize=fs.BODY_PT)
    lo = 5 * math.floor((min(ys) - 2) / 5)
    ax.set_ylim(lo, 16)
    ax.set_xlim(-0.6, len(ORDER) - 0.4)
    beaten = max(d["H4a"]["B2"]["LOSO_beats"] for d in (d2, d1))      # from the decide outputs, not typed
    folds = d2["H4a"]["B2"]["LOSO_folds"]
    x0 = 0.03
    fig.text(x0, 0.93, "Does the isotherm step predict", fontsize=fs.MAX_PT, ha="left", va="top", fontweight="bold")
    fig.text(x0, 0.84, "a sorbent's water-uptake rate?", fontsize=fs.MAX_PT, ha="left", va="top", fontweight="bold")
    fig.text(x0, 0.68, "Pre-registered test, each sorbent held out:", fontsize=fs.BODY_PT, ha="left", va="top")
    fig.text(x0, 0.60, "7 MOFs and a silica gel (open DVS data)", fontsize=fs.BODY_PT, ha="left", va="top")
    fig.text(x0, 0.44, f"Result: {beaten} of {folds}", fontsize=fs.MAX_PT, ha="left", va="top", fontweight="bold")
    fig.text(x0, 0.35, "sorbents where the isotherm-predicted", fontsize=fs.BODY_PT, ha="left", va="top")
    fig.text(x0, 0.27, "rate constant beat a shared one", fontsize=fs.BODY_PT, ha="left", va="top")
    fig.text(x0, 0.12, "Measure the rate of a new sorbent.", fontsize=fs.MAX_PT, ha="left", va="top", fontweight="bold")
    fig.text(0.75, 0.015, "circles, squares: two dry-mass rules", fontsize=fs.SMALL_PT, ha="center", va="bottom")
    fs.save(fig, stem, inputs=sys.argv[1:3])


if __name__ == "__main__":
    main()
