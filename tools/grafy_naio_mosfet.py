"""Nakreslí dva grafy k NAIO s popisky V_GS − V_T: výstupní charakteristiky NMOS a převod diferenčního páru.

Použití (z kořene repa): python tools/grafy_naio_mosfet.py
Výstup: magistr/B2M34NAIO/img/mosfet-vystupni.svg a dif-par-prevod.svg
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "magistr", "B2M34NAIO", "img")
BETA, LAMBDA = 1145.0, 0.08  # µA/V² a 1/V, ilustrativní hodnoty
MODRA, CERVENA = "#1f5fa8", "#c0392b"
ROZDIL = r"$V_{GS}-V_T$"


def proud(vds, vgt):
    """Proud drainu NMOS podle kvadratického zákona s modulací délky kanálu.

    vds: napětí drain-source (V), pole; vgt: V_GS − V_T (V). Vrací proud v µA.
    """
    v = np.minimum(vds, vgt)
    return BETA * (vgt * v - v**2 / 2) * (1 + LAMBDA * vds)


def osy(sirka, vyska):
    """Založí obrázek dané velikosti (palce) s mřížkou a bez horní a pravé osy. Vrací (fig, ax)."""
    fig, ax = plt.subplots(figsize=(sirka, vyska))
    ax.grid(color="#cccccc", lw=0.6, alpha=0.7)
    ax.spines[["top", "right"]].set_visible(False)
    return fig, ax


def vystupni():
    """Uloží výstupní charakteristiky NMOS s hranicí saturace do mosfet-vystupni.svg. Nic nevrací."""
    fig, ax = osy(6.9, 4.0)
    vds = np.linspace(0, 2.5, 501)
    for vgt in (0.2, 0.3, 0.4, 0.5):
        i = proud(vds, vgt)
        ax.plot(vds, i, color=MODRA, lw=2)
        ax.text(2.52, i[-1], f"{ROZDIL} = {vgt:.1f} V".replace(".", ","), va="center")
    h = np.linspace(0, 0.55, 100)
    ax.plot(h, proud(h, h), "--", color=CERVENA, lw=1.8)
    ax.text(0.58, 183, r"hranice saturace: $V_{DS}=V_{GS}-V_T$", color=CERVENA, fontsize=11, va="center")
    ax.text(1.5, 142, "saturace", fontsize=11, weight="bold", ha="center")
    ax.set(xlim=(0, 2.5), ylim=(0, 200), xlabel=r"$V_{DS}$ (V)", ylabel=r"$I_D$ (µA)")
    fig.tight_layout()
    fig.savefig(os.path.join(IMG, "mosfet-vystupni.svg"))
    plt.close(fig)


def prevod():
    """Uloží převodní charakteristiku diferenčního páru do dif-par-prevod.svg. Nic nevrací."""
    fig, ax = osy(6.4, 3.8)
    x = np.linspace(-2.2, 2.2, 601)
    m = np.clip(x, -np.sqrt(2), np.sqrt(2))
    y = 0.5 + 0.5 * m * np.sqrt(1 - m**2 / 4)
    ax.plot(x, y, color=MODRA, lw=2.2, label=r"$I_{D1}/I_{TAIL}$")
    ax.plot(x, 1 - y, color=CERVENA, lw=2.2, label=r"$I_{D2}/I_{TAIL}$")
    for s in (-1, 1):
        ax.axvline(s * np.sqrt(2), ls="--", color="#777777", lw=1.3)
    ax.text(1.45, 0.08, r"$\sqrt{2}\,(V_{GS}-V_T)$", fontsize=10)
    ax.set(xlabel=r"$V_{ID}\,/\,(V_{GS}-V_T)$, kde $V_{GS}-V_T$ je v klidu", ylabel=r"podíl proudu $I_{TAIL}$")
    ax.legend(loc="center right")
    fig.tight_layout()
    fig.savefig(os.path.join(IMG, "dif-par-prevod.svg"))
    plt.close(fig)


if __name__ == "__main__":
    vystupni()
    prevod()
