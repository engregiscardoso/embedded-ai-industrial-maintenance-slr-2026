"""PRISMA 2020 flow diagram of the review (260 studies), drawn as a vector PDF.

Every box is sized from its own text (measured with the renderer), so no text can cross a border.
Numbers: access.tex (Results) and README.md (steps 1-5 and snowballing table).
Usage: python prisma_flow.py --out <folder>
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

plt.rcParams.update({"font.family": "Liberation Serif", "pdf.fonttype": 42, "ps.fonttype": 42})

FS = 6.2            # font size (pt)
LH = 1.18           # line height factor
PAD_X, PAD_Y = 0.04, 0.025   # inches
FIG_W = 7.16        # IEEE two-column text width (in)
LABEL_W = 0.24      # phase label column
GAP_X = 0.12        # horizontal gap between columns
GAP_Y = 0.10        # vertical gap between rows
COLS = [1.40, 1.84, 1.40, 1.84]   # DB main, DB excluded, SB main, SB excluded
GREY = "#e9e9e9"

# (bold title, [lines]); italic lines start with "~"
DB = {
    "id": ("Records identified (n = 6,273)",
           ["Scopus 2,851; IEEE Xplore 2,117; ACM DL 1,305 (searched on September 9, 2026)"]),
    "id_x": ("Removed before screening (n = 4,277)",
             ["Duplicates 1,208 (+2 at screening); document type 543; search-string filter 2,193; "
              "reviews and surveys 331"]),
    "ta": ("Title and abstract, 3 LLMs, \u2265 2 of 3 (n = 1,996)", []),
    "ta_x": ("Excluded (n = 1,381)", ["Fewer than two model approvals"]),
    "ret": ("Reports sought for retrieval (n = 615)", []),
    "ret_x": ("Not retrieved (n = 64)", []),
    "ft": ("Full text assessed by Claude (n = 551)", []),
    "ft_x": ("Excluded by Claude (n = 387)",
             ["Edge inference not shown 294; simulated data 32; maintenance not central 25; "
              "no AI model 20; non-industrial 16"]),
    "au": ("Read in full by the authors (n = 164)", []),
    "au_x": ("Excluded by the authors (n = 14)",
             ["Edge inference not shown 8; data or validation not described 4; simulation only 1; "
              "full text unavailable 1"]),
    "ex": ("Data extraction by the authors (n = 150)", []),
    "ex_x": ("Removed during data extraction (n = 92)",
             ["Inference hardware not identified 45; edge execution only proposed, simulated or estimated 15; "
              "unclear 11; no on-device results 7; workstation or server only 7; simulated data 4; "
              "device only acquires data 3"]),
    "inc": ("Included from databases (n = 58)", []),
}
SB = {
    "id": ("New records identified (n = 12,462)",
           ["Rounds 1, 2, 3: 4,313; 4,079; 4,070 (OpenAlex, December 10 and 11, 2026)"]),
    "id_x": ("Removed before screening (n = 10,633)",
             ["Document type 690; search-string filter 9,742; reviews and surveys 201"]),
    "ta": ("Title and abstract, same rule (n = 1,829)", ["Rounds: 550; 695; 584"]),
    "ta_x": ("Excluded (n = 895)", ["Rounds: 310; 345; 240"]),
    "ret": ("Reports sought for retrieval (n = 934)", []),
    "ret_x": ("Not retrieved or not assessed (n = 85)", ["Not accessible 84; no full-text decision 1"]),
    "ft": ("Full text assessed by Claude (n = 849)", []),
    "ft_x": ("Excluded by Claude (n = 509)", ["Rounds: 125; 171; 213"]),
    "au": ("Additional LLM check and authors\u2019 reading (n = 340)", []),
    "au_x": ("Excluded (n = 114; 112 by the check, 2 by the authors)",
             ["Edge inference not shown 74; non-industrial 28; simulated data 5; not in English 3; "
              "publication type 2; no AI model 2"]),
    "ex": ("Data extraction by the authors (n = 226)", []),
    "ex_x": ("Removed during data extraction (n = 24)",
             ["No on-device results 13; edge execution only simulated or estimated 7; unclear 2; "
              "hardware not identified 1; simulated data 1"]),
    "inc": ("Included from snowballing (n = 202)", ["Rounds: 49; 93; 60"]),
}
TOTAL = ("Total studies included in the review (n = 260)", ["58 from databases + 202 from snowballing"])
ROWS = ["id", "ta", "ret", "ft", "au", "ex", "inc"]


class Measure:
    def __init__(self, fig):
        self.fig = fig
        self.r = fig.canvas.get_renderer()

    def width(self, s, bold=False, italic=False):
        t = self.fig.text(0, 0, s, fontsize=FS, fontweight="bold" if bold else "normal",
                          fontstyle="italic" if italic else "normal")
        w = t.get_window_extent(self.r).width / self.fig.dpi
        t.remove()
        return w

    def wrap(self, s, maxw, bold=False, italic=False):
        out, cur = [], ""
        for word in s.split(" "):
            cand = (cur + " " + word).strip()
            if cur and self.width(cand, bold, italic) > maxw:
                out.append(cur)
                cur = word
            else:
                cur = cand
        out.append(cur)
        return out


def nb(s):
    """Keeps "(n = 12)" and "Round 1: 550" together on one line."""
    import re
    s = s.replace("n = ", "n\u00a0=\u00a0")
    return re.sub(r"(Round \d+): (\d+)", "\\1:\u00a0\\2", s).replace("Round ", "Round\u00a0")


def layout_box(m, box, w, center=False):
    """Returns list of (text, bold, italic) wrapped lines and the box height (in)."""
    title, lines = box
    title, lines = nb(title), [nb(l) for l in lines]
    inner = w - 2 * PAD_X
    rows = [(l, True, False) for l in m.wrap(title, inner, bold=True)]
    for l in lines:
        it = l.startswith("~")
        l = l.lstrip("~")
        rows += [(x, False, it) for x in m.wrap(l, inner, italic=it)]
    for txt, b, i in rows:   # safety check: nothing wider than the box
        assert m.width(txt, b, i) <= inner + 1e-6, txt
    h = len(rows) * FS * LH / 72 + 2 * PAD_Y
    return rows, h


def draw_box(ax, x, ytop, w, rows, h, center=False, fill="white"):
    ax.add_patch(Rectangle((x, ytop - h), w, h, facecolor=fill, edgecolor="#333333", lw=0.6))
    y = ytop - PAD_Y - FS * LH / 72 * 0.78
    for txt, b, i in rows:
        ax.text(x + (w / 2 if center else PAD_X), y, txt, fontsize=FS, ha="center" if center else "left",
                va="baseline", fontweight="bold" if b else "normal", fontstyle="italic" if i else "normal")
        y -= FS * LH / 72


def arrow(ax, p0, p1):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=6, lw=0.6, color="#333333",
                                 shrinkA=0, shrinkB=0))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=".")
    a = ap.parse_args()

    fig = plt.figure(figsize=(FIG_W, 11))
    m = Measure(fig)
    xs = [LABEL_W + 0.06]
    for w in COLS[:-1]:
        xs.append(xs[-1] + w + GAP_X)
    assert xs[-1] + COLS[-1] <= FIG_W + 1e-6, "columns wider than the page"

    # wrap every box and compute the row heights
    L = {}
    for side, D, c0 in (("db", DB, 0), ("sb", SB, 2)):
        for k, box in D.items():
            col = c0 + (1 if k.endswith("_x") else 0)
            L[(side, k)] = (col,) + layout_box(m, box, COLS[col])
    row_h = {}
    for r in ROWS:
        row_h[r] = max(L[(s, k)][2] for s in ("db", "sb") for k in (r, r + "_x") if (s, k) in L)
    tot_w = 2.4
    tot_rows, tot_h = layout_box(m, TOTAL, tot_w)
    head_h = FS * LH / 72 + 2 * PAD_Y + 0.02

    height = 0.05 + head_h + GAP_Y + sum(row_h.values()) + GAP_Y * (len(ROWS) - 1) + GAP_Y * 1.6 + tot_h + 0.05
    fig.set_size_inches(FIG_W, height)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, FIG_W)
    ax.set_ylim(0, height)
    ax.axis("off")

    # headers
    y = height - 0.05
    for (c0, title) in ((0, "Identification of studies via databases"),
                        (2, "Identification of studies via snowballing (backward and forward, three rounds)")):
        w = COLS[c0] + GAP_X + COLS[c0 + 1]
        rows, _ = layout_box(m, (title, []), w)
        ax.add_patch(Rectangle((xs[c0], y - head_h), w, head_h, facecolor=GREY, edgecolor="#333333", lw=0.6))
        ax.text(xs[c0] + w / 2, y - head_h / 2, title, fontsize=FS, fontweight="bold", ha="center", va="center")
    y -= head_h + GAP_Y

    # rows
    top = {}
    for r in ROWS:
        top[r] = y
        for s in ("db", "sb"):
            for k in (r, r + "_x"):
                if (s, k) not in L:
                    continue
                col, rows, h = L[(s, k)]
                draw_box(ax, xs[col], y, COLS[col], rows, h, center=(r == "inc"))
        y -= row_h[r] + GAP_Y

    # arrows: main column down, main to exclusion box
    for s, c0 in (("db", 0), ("sb", 2)):
        xc = xs[c0] + COLS[c0] / 2
        for r0, r1 in zip(ROWS[:-1], ROWS[1:]):
            arrow(ax, (xc, top[r0] - L[(s, r0)][2]), (xc, top[r1]))
        for r in ROWS:
            if (s, r + "_x") in L:
                h = min(L[(s, r)][2], L[(s, r + "_x")][2])
                yy = top[r] - h / 2
                arrow(ax, (xs[c0] + COLS[c0], yy), (xs[c0 + 1], yy))

    # total box and the two converging arrows
    tx = xs[0] + (xs[3] + COLS[3] - xs[0]) / 2 - tot_w / 2
    ty = top["inc"] - row_h["inc"] - GAP_Y * 1.6
    draw_box(ax, tx, ty, tot_w, tot_rows, tot_h, center=True, fill=GREY)
    for s, c0 in (("db", 0), ("sb", 2)):
        xc = xs[c0] + COLS[c0] / 2
        yb = top["inc"] - L[(s, "inc")][2]
        ymid = (yb + ty) / 2
        tgt = tx + (0.35 if s == "db" else tot_w - 0.35)
        ax.plot([xc, xc, tgt], [yb, ymid, ymid], color="#333333", lw=0.6)
        arrow(ax, (tgt, ymid), (tgt, ty))

    # phase labels
    phases = [("Identification", height - 0.05, top["id"] - row_h["id"]),
              ("Screening", top["ta"], top["ex"] - row_h["ex"]),
              ("Included", top["inc"], ty - tot_h)]
    for name, y0, y1 in phases:
        ax.add_patch(Rectangle((0.03, y1), LABEL_W - 0.03, y0 - y1, facecolor=GREY, edgecolor="#333333", lw=0.6))
        ax.text(0.03 + (LABEL_W - 0.03) / 2, (y0 + y1) / 2, name, rotation=90, fontsize=FS + 0.4,
                fontweight="bold", ha="center", va="center")
        assert m.width(name, bold=True) * (FS + 0.4) / FS + 2 * PAD_Y <= y0 - y1, name

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "PRISMA_flow_260.pdf")
    fig.savefig(out / "PRISMA_flow_260.png", dpi=300)
    print("height (in):", round(height, 2))


if __name__ == "__main__":
    main()
