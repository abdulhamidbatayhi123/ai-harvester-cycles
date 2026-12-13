"""Set-up figure (schematic; reads no data, carries no result): what was measured and what the model computes.

a  the dynamic vapor sorption measurement: dry and wet carrier gas mixed to the set humidity RH_flow, flowing over a
   milligram powder layer on the pan of a microbalance at temperature T; the mass m(t) is recorded.
b  one humidity step: RH_flow jumps, the uptake w(t) follows; t63 is the time to 63 % of the step's change Delta w.
c  the isotherm-driven model B0: the uptake w(t) sets the humidity in equilibrium with the sorbent, RH_bed(w), read
   from the isotherm; the rate is k''/m times the gap RH_flow - RH_bed(w). RH50 is the humidity at which the isotherm
   reaches half its uptake at 30 % RH.
Curves are illustrative (a logistic isotherm and a first-order response), not data. The script refuses to save if a
text of panel a leaves its box.

usage: python -I figures/fig_setup.py figures/out/fig_setup
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from p4 import figstyle as fs  # noqa: E402

import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402


def iso(rh):
    """Illustrative stepped isotherm (wt%): a logistic step at 15 % RH."""
    return 3.0 + 0.04 * rh + 30.0 / (1.0 + np.exp(-(rh - 15.0) / 1.6))


def main():
    stem = sys.argv[1]
    fs.apply()
    fig = plt.figure(figsize=(fs.W2, 62 * fs.MM))
    FS2 = fs.SMALL_PT
    dark = fs.OI["dark"]

    # a: instrument
    ax = fig.add_axes([0.0, 0.02, 0.36, 0.86])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 80)
    ax.axis("off")
    boxes, texts = [], []

    def box(x, y, w, h, fc="white", ec=dark, lw=0.7):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.5", fc=fc, ec=ec, lw=lw))
        boxes.append((x, y, w, h))
        return len(boxes) - 1

    def text(x, y, s, b, **kw):
        texts.append((ax.text(x, y, s, fontsize=FS2, ha="center", va="center", **kw), b))

    def arrow(p, q):
        ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>,head_length=2.2,head_width=1.1", color=dark, lw=0.7,
                                     shrinkA=0, shrinkB=0, mutation_scale=1.0))

    b = box(1, 58, 27, 12, fc="#F2F2F2")
    text(14.5, 64, "dry gas", b)
    b = box(1, 38, 27, 12, fc="#E3F1FA")
    text(14.5, 46.5, "gas saturated", b)
    text(14.5, 41.5, "with water", b)
    b = box(34, 46, 24, 16)
    text(46, 57, "mixing to", b)
    text(46, 51, "set RH flow", b)
    arrow((28.5, 64), (33.5, 57))
    arrow((28.5, 44), (33.5, 51))
    arrow((58.5, 54), (63.5, 54))
    b = box(64, 8, 35, 62, fc="#FBF3E2", ec=fs.OI["orange"])
    text(81.5, 66, "chamber at T", b)
    ax.add_patch(Rectangle((73.5, 40), 16, 2.2, fc=dark, ec=dark))
    ax.add_patch(Rectangle((75.5, 42.2), 12, 3.0, fc=fs.OI["sky"], ec=dark, lw=0.5))
    ax.plot([81.5, 81.5], [40, 30], color=dark, lw=0.7)
    text(81.5, 50.5, "powder, mg", b)
    b2 = box(66, 14, 31, 15)
    text(81.5, 24.5, "microbalance", b2)
    text(81.5, 18.5, "mass m(t)", b2)
    fs.letter(ax, "a", x=0.0, y=0.98)

    # b: one humidity step and the uptake response
    t = np.linspace(-5, 40, 400)
    tau = 6.0
    rh = np.where(t < 0, 0.0, 30.0)
    w = np.where(t < 0, 0.0, 1.0 - np.exp(-np.clip(t, 0, None) / tau))
    axb = fig.add_axes([0.44, 0.20, 0.22, 0.66])
    axb.plot(t, w, color=fs.OI["black"], lw=1.0)
    axb.axhline(0.632, color=fs.OI["grey"], lw=0.6, ls="--")
    axb.plot([tau, tau], [0, 0.632], color=fs.OI["grey"], lw=0.6, ls="--")
    axb.text(tau + 1.0, 0.08, "t63", fontsize=FS2)
    axb.text(24, 0.66, "63 % of Δw", fontsize=FS2)
    axb.set_xlabel("time after the step (min)")
    axb.set_ylabel("uptake change / Δw")
    axb.set_ylim(-0.02, 1.25)
    axb.set_xticks([0, 10, 20, 30, 40])
    axr = axb.twinx()
    axr.plot(t, rh, color=fs.OI["blue"], lw=0.8, ls=":")
    axr.set_ylim(-1, 37)
    axr.set_ylabel("RH flow (% RH), dotted")
    axr.spines["right"].set_visible(True)
    fs.letter(axb, "b", x=-0.36, y=1.02)

    # c: the isotherm-driven model
    r = np.linspace(0, 30, 300)
    axc = fig.add_axes([0.77, 0.20, 0.22, 0.66])
    axc.plot(r, iso(r), color=fs.OI["black"], lw=1.0)
    w30 = iso(30.0)
    rh50 = r[np.argmin(abs(iso(r) - w30 / 2))]
    axc.plot([rh50, rh50], [0, w30 / 2], color=fs.OI["grey"], lw=0.6, ls="--")
    axc.plot([0, rh50], [w30 / 2, w30 / 2], color=fs.OI["grey"], lw=0.6, ls="--")
    axc.text(rh50 + 0.5, 0.8, "RH50", fontsize=FS2)
    wnow = 8.0
    rbed = r[np.argmin(abs(iso(r) - wnow))]
    rflow = 24.0
    axc.plot([0, rbed], [wnow, wnow], color=fs.OI["vermilion"], lw=0.7)
    axc.plot(rbed, wnow, "o", ms=3, color=fs.OI["vermilion"])
    axc.text(0.6, wnow + 1.2, "current w", fontsize=FS2)
    axc.axvline(rflow, color=fs.OI["blue"], lw=0.8, ls=":")
    axc.plot([rbed, rbed], [0, wnow], color=fs.OI["vermilion"], lw=0.6, ls="--")
    axc.annotate("", xy=(rflow, wnow), xytext=(rbed, wnow),
                 arrowprops=dict(arrowstyle="<->", color=dark, lw=0.7, shrinkA=0, shrinkB=0))
    axc.text(19.4, wnow + 1.5, "driving force", fontsize=FS2, ha="center")
    axc.text(rbed - 0.4, 0.8, "RH bed(w)", fontsize=FS2, ha="right")
    axc.text(rflow - 0.4, 37.5, "RH flow", fontsize=FS2, ha="right")
    axc.set_xlabel("relative humidity (% RH)")
    axc.set_ylabel("uptake w (wt%)")
    axc.set_xlim(0, 30)
    axc.set_ylim(0, 40)
    fs.letter(axc, "c", x=-0.36, y=1.02)

    # layout check for panel a
    fig.canvas.draw()
    inv = ax.transData.inverted()
    for tx, k in texts:
        e = tx.get_window_extent()
        (x0, y0), (x1, y1) = inv.transform([[e.x0, e.y0], [e.x1, e.y1]])
        x, y, w_, h = boxes[k]
        assert x + 0.4 <= x0 and x1 <= x + w_ - 0.4 and y + 0.3 <= y0 and y1 <= y + h - 0.3, \
            f"text leaves its box: {tx.get_text()!r}"
    fs.save(fig, stem, inputs=[])


if __name__ == "__main__":
    main()
