"""
navigator_project1_analytics.py
Incoterms & Modal Split Analysis
Employer: Navigator Logistics Canada
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"


def main():
    rng = np.random.default_rng(1324)
    incoterms = ['FOB', 'CIF', 'DAP', 'FCA', 'CPT', 'EXW']
    shares_base = [28, 26, 22, 15, 6, 3]
    total_s = sum(shares_base)
    shares = [s/total_s*100 for s in shares_base]
    fca_start = 11.0; fca_end = 21.5
    fca_trend = [fca_start + (fca_end-fca_start)*i/23 + rng.normal(0, 0.55) for i in range(24)]
    months = list(range(1, 25)); xlabels = [f"M{i}" for i in range(1, 25)]
    colors_pie = [NAVY, TEAL, AMBER, SLATE, RED, "#78909C"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor(LGREY); ax1.set_facecolor("white"); ax2.set_facecolor("white")
    ax1.pie(shares, labels=incoterms, autopct="%1.1f%%", colors=colors_pie[:len(incoterms)],
        startangle=140, textprops={"fontsize": 8})
    ax1.set_title("Incoterms Distribution -- Navigator Logistics Canada", fontsize=10, color=NAVY, fontweight="bold")
    ax2.plot(months, fca_trend, color=TEAL, linewidth=2, marker="o", markersize=3)
    ax2.axhline(fca_start, color=SLATE, linestyle="--", linewidth=1, label=f"Start {fca_start}%")
    ax2.axhline(fca_end, color=AMBER, linestyle="--", linewidth=1, label=f"Target {fca_end}%")
    ax2.set_title("FCA Adoption Trend -- 24 Months", fontsize=10, color=NAVY, fontweight="bold")
    ax2.set_xlabel("Month", fontsize=8); ax2.set_ylabel("FCA Share (%)", fontsize=8)
    ax2.set_xticks(months[::2]); ax2.set_xticklabels(xlabels[::2], fontsize=7); ax2.legend(fontsize=7)
    fig.tight_layout(pad=1.5)
    fig.savefig("navigator_project1_chart.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

if __name__ == "__main__":
    main()
