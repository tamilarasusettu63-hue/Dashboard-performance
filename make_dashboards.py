"""Draws the SAME made-up data twice: a badly designed dashboard (before) and a redesigned one (after)."""
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
revenue = [62, 68, 66, 74, 71, 83]                       # Rs lakh
orders = [1240, 1360, 1320, 1480, 1420, 1660]
regions = {"South": 118, "West": 96, "North": 92, "East": 64, "Central": 34, "North-East": 20}   # Rs lakh
cats = {"Bags": 70, "Pens": 22, "Books": 48, "Bottles": 51, "Audio": 98, "Mice": 40, "Cables": 31, "Other": 64}
TARGET = 400
assert sum(revenue) == sum(regions.values()) == sum(cats.values()) == 424 and sum(orders) == 8480

# ---------------- BEFORE ----------------
rainbow = plt.cm.gist_rainbow
fig = plt.figure(figsize=(13, 7.5), facecolor="#dddddd")
fig.text(.02, .96, "Dashboard", fontsize=14)
for i, (v, t) in enumerate([("424", "rev"), ("8480", "ord"), ("5000", "aov"), ("106", "tgt"), ("17", "x"), ("3.2", "y")]):
    fig.text(.02 + i * .075, .90, v, fontsize=11, color=rainbow(i / 6), fontweight="bold"); fig.text(.02 + i * .075, .875, t, fontsize=6)
a = fig.add_axes([.04, .50, .28, .32]); a.bar(months, revenue, color=[rainbow(i / 6) for i in range(6)]); a.set_ylim(60, 84)   # truncated axis
a.grid(True, color="black", alpha=.5); a.set_title("Data", fontsize=8)
b = fig.add_axes([.38, .50, .28, .32]); b.plot(months, revenue, "r-o"); b.set_ylabel("")
b2 = b.twinx(); b2.plot(months, orders, "g--s"); b.legend(["revenue", "orders"], loc="center"); b.set_title("Revenue and orders and trend", fontsize=8)  # dual axis, legend over data
c = fig.add_axes([.68, .46, .30, .40]); c.pie(list(cats.values()), labels=list(cats), colors=[rainbow(i / 8) for i in range(8)], textprops={"fontsize": 6}, startangle=40); c.set_title("Share", fontsize=8)  # 8-slice rainbow pie
d = fig.add_axes([.04, .08, .45, .30]); d.barh(list(regions), list(regions.values()), color=[rainbow(i / 6) for i in range(6)]); d.grid(True, color="black", alpha=.5); d.set_title("Regions", fontsize=8)  # unsorted-ish, no labels
e = fig.add_axes([.56, .08, .40, .30]); e.scatter(orders, revenue, c=range(6), cmap="gist_rainbow", s=80); e.grid(True, color="black", alpha=.5); e.set_title("Other", fontsize=8)
for ax in fig.axes: ax.tick_params(labelsize=6)
fig.savefig("before-dashboard.png", dpi=110); plt.close()

# ---------------- AFTER ----------------
G, D, GR, BG = "#059669", "#064e3b", "#cbd5e1", "#ffffff"
fig = plt.figure(figsize=(13, 7.5), facecolor=BG)
fig.text(.03, .94, "Revenue reached Rs 4.24 crore in H1 (106% of target); South and West bring half of it", fontsize=17, fontweight="bold", color=D)
fig.text(.03, .905, "Sample data, Jan to Jun 2026. Revenue in Rs lakh. Target Rs 400 lakh (assumed).", fontsize=10, color="#6b7280")
for i, (v, t) in enumerate([("Rs 424 lakh", "Revenue"), ("106%", "of target"), ("8,480", "Orders"), ("Rs 5,000", "Average order")]):
    x = .03 + i * .16
    fig.patches.append(plt.Rectangle((x, .76), .145, .11, transform=fig.transFigure, color="#ecfdf5", zorder=0))
    fig.text(x + .0725, .83, v, ha="center", fontsize=18, fontweight="bold", color=D); fig.text(x + .0725, .78, t, ha="center", fontsize=10, color="#374151")
a = fig.add_axes([.06, .10, .40, .55]); a.plot(months, revenue, color=D, linewidth=3, marker="o"); a.set_ylim(0, 95)
a.set_title("Revenue by month (Rs lakh): June is the best month", loc="left", fontsize=12, fontweight="bold")
for m, r in zip(months, revenue): a.text(m, r + 4, str(r), ha="center", fontsize=10, color=D)
a.annotate("Best month", xy=("Jun", 83), xytext=("Apr", 90), arrowprops=dict(arrowstyle="->"), fontsize=10)
b = fig.add_axes([.60, .10, .36, .55]); rs = dict(sorted(regions.items(), key=lambda kv: kv[1]))
cols = [D if k in ("South", "West") else GR for k in rs]; b.barh(list(rs), list(rs.values()), color=cols)
for k, v in rs.items(): b.text(v + 2, k, f"{v}  ({v / 424 * 100:.0f}%)", va="center", fontsize=10)
b.set_xlim(0, 150); b.set_title("Revenue by region (Rs lakh): South and West = 50%", loc="left", fontsize=12, fontweight="bold")
for ax in (a, b): ax.spines[["top", "right"]].set_visible(False); ax.tick_params(labelsize=10)
a.set_yticks([]); a.spines["left"].set_visible(False); b.set_xticks([])
fig.savefig("after-dashboard.png", dpi=110); plt.close()
print("saved before-dashboard.png and after-dashboard.png")
