"""Draws pilot_figure.pdf and .png from results.csv. Needs matplotlib."""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "pdf.fonttype": 42})
BLUE, INK, MUTED, GRID = "#257de0", "#191919", "#666666", "#e6e6e6"
rows = list(csv.DictReader(open("results.csv", encoding="utf-8")))
val = lambda g, n: next(float(r["percent"]) for r in rows if r["group"] == g and r["name"] == n and r["measure"] == "names a funder")
langs = [(n, val("language", n)) for n in ("English", "Portuguese", "French", "Spanish")]
names = {"Congo": "Republic of the Congo", "Ivory Coast": "Côte d’Ivoire"}
pick = ["Malawi", "Mozambique", "Uganda", "Zambia", "Kenya", "South Africa", "Ethiopia", "Rwanda", "Ghana", "Burkina Faso", "DR Congo", "Senegal", "Cameroon", "Ivory Coast", "Egypt", "Nigeria", "Tunisia", "Morocco"]
lands = sorted([(names.get(n, n), val("author country", n)) for n in pick], key=lambda x: -x[1])

fig = plt.figure(figsize=(8.27, 11.69))
def panel(box, data, title):
    ax = fig.add_axes(box); n = len(data)
    for i, (name, v) in enumerate(data):
        ax.barh(i, v, height=0.62, color=BLUE, linewidth=0, zorder=2)
        ax.text(v + 1, i, f"{v:.1f}%", va="center", fontsize=9, color=INK)
    ax.set_yticks(range(n)); ax.set_yticklabels([d[0] for d in data], fontsize=9.5, color=INK); ax.invert_yaxis()
    ax.set_xlim(0, 82); ax.set_xticks([0, 20, 40, 60, 80]); ax.set_xticklabels(["0", "20", "40", "60", "80%"], fontsize=8.5, color=MUTED)
    ax.grid(axis="x", color=GRID, linewidth=0.8, zorder=0); ax.tick_params(length=0)
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_title(title, loc="left", fontsize=11, color=INK, fontweight="bold", pad=8, x=-0.235)
fig.text(0.08, 0.945, "Few health articles outside English name a funder in OpenAlex", fontsize=15.5, fontweight="bold", color=INK)
fig.text(0.08, 0.897, "Share of health sciences articles, 2015 to 2025, whose OpenAlex record names at least one funder.\nAll 12,842,283 articles: 25.5%.", fontsize=10, color=MUTED, linespacing=1.5)
panel([0.255, 0.725, 0.66, 0.125], langs, "By language of the article")
panel([0.255, 0.165, 0.66, 0.495], lands, "By country of any author, selected African countries")
fig.text(0.08, 0.075, "Source: OpenAlex API, read on 29 December 2026. Health sciences means primary topic domain 4. An article counts once for each country\nof its authors. A missing funder can mean that nobody paid, that the paper does not say, or that the record lost it. This pilot cannot tell\nthem apart, which is the reason for the hand-read sample in the proposal. Code and data: pilot.py and results.csv.\nAyomide Agbaje, December 2026.", fontsize=8, color=MUTED, linespacing=1.55)
fig.savefig("pilot_figure.pdf"); fig.savefig("pilot_figure.png", dpi=110)
