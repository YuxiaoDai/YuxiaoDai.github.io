"""Figure 11: the same PIT-4B-FT model, used two ways, with and without look-ahead.

Every number is copied from the papers, not estimated:
  PIT      Kelly, Malamud, Schwab & Xu (2026), arXiv:2607.11889v3, Figure 3
           PIT-4B-FT point-in-time 1.53, full-sample (2024 model) 1.18
  DatedGPT Yan, Tang, Gao, Jiang & Lu (2026), arXiv:2603.11838v2, Table 3
           PIT-4B-FT Panel A (point-in-time) 0.86, Panel C (2024 model) 1.46

Usage:
    python make_fig11.py            # writes fig11_same_model_two_uses_{en,zh}.png next to the post
The Chinese version needs a CJK font (Noto Sans CJK SC, Microsoft YaHei, PingFang SC, ...).
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

POST_DIR = Path(__file__).resolve().parent.parent

# (point-in-time, look-ahead) Sharpe for each use of PIT-4B-FT
CLEAN = [1.53, 0.86]
LEAK = [1.18, 1.46]

BLUE, ORANGE = "#257de0", "#f47230"
GRAY_LIGHT = "#d9d9d9"
TEXT, TEXT2, GRID = "#191919", "#666666", "#e8e8e8"

CJK_FONTS = ["Noto Sans CJK SC", "Noto Sans SC", "Source Han Sans SC", "Microsoft YaHei",
             "PingFang SC", "SimHei"]

LABELS = {
    "zh": dict(
        title="同一个模型，两种用法，偷看的影响方向相反",
        sub="PIT-4B 微调版的样本外年化 Sharpe：不偷看（逐年版本） vs 偷看（2024 版模型）",
        groups=["PIT 论文\n新闻 embedding · 月度组合", "DatedGPT 论文\n直接问新闻好坏 · 日度多空"],
        clean="不偷看", leak="偷看",
        src="数据：Kelly et al. (2026) 图 3；Yan et al. (2026) 表 3。两种设定的策略不同，Sharpe 只在组内比较。",
        ylab="样本外年化 Sharpe"),
    "en": dict(
        title="Same model, two uses, opposite effect of look-ahead",
        sub="Out-of-sample Sharpe of PIT-4B-FT: point-in-time vintages vs the 2024 model",
        groups=["PIT paper\nnews embeddings · monthly portfolios",
                "DatedGPT paper\nheadline sentiment prompt · daily long-short"],
        clean="Point-in-time", leak="Look-ahead (2024 model)",
        src="Data: Kelly et al. (2026) Fig. 3; Yan et al. (2026) Table 3. "
            "The strategies differ, so compare Sharpe within each group only.",
        ylab="Out-of-sample Sharpe"),
}


def pick_font(lang):
    if lang == "en":
        return ["DejaVu Sans"]
    installed = {f.name for f in fm.fontManager.ttflist}
    found = [name for name in CJK_FONTS if name in installed]
    if not found:
        raise SystemExit("No CJK font found; install Noto Sans CJK SC to draw the Chinese version.")
    return found


def draw(lang):
    T = LABELS[lang]
    plt.rcParams.update({"font.family": pick_font(lang), "axes.unicode_minus": False,
                         "figure.dpi": 100, "savefig.dpi": 200})
    fig = plt.figure(figsize=(8, 5.2))
    ax = fig.add_axes([0.1, 0.17, 0.86, 0.6])
    w, gap = 0.32, 0.02
    for x in (0, 1):
        for val, off, col in ((CLEAN[x], -w / 2 - gap / 2, BLUE), (LEAK[x], w / 2 + gap / 2, ORANGE)):
            ax.bar(x + off, val, w, color=col, zorder=2)
            ax.text(x + off, val + 0.04, f"{val:.2f}", ha="center", va="bottom", fontsize=12,
                    color=TEXT, fontweight="bold")
    ax.set_xticks([0, 1], T["groups"], fontsize=10.5, color=TEXT)
    ax.set_ylim(0, 1.85)
    ax.set_ylabel(T["ylab"], color=TEXT2, fontsize=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRAY_LIGHT)
        ax.spines[s].set_linewidth(0.8)
    ax.tick_params(colors=TEXT2, labelsize=10, length=0)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in (BLUE, ORANGE)]
    ax.legend(handles, [T["clean"], T["leak"]], loc="upper right", frameon=False, fontsize=10,
              ncol=2, bbox_to_anchor=(1, 1.06))
    fig.text(0.04, 0.965, T["title"], fontsize=16, fontweight="bold", color=TEXT, va="top")
    fig.text(0.04, 0.905, T["sub"], fontsize=11, color=TEXT2, va="top")
    fig.text(0.04, 0.025, T["src"], fontsize=8.5, color=TEXT2, va="bottom")
    out = POST_DIR / f"fig11_same_model_two_uses_{lang}.png"
    fig.savefig(out, facecolor="white")
    plt.close(fig)
    print("wrote", out)


if __name__ == "__main__":
    for lang in ("en", "zh"):
        draw(lang)
