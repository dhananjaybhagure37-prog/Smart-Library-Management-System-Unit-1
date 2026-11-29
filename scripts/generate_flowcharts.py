"""Generate crisp, readable flowchart PNG images for all Unit 1 operations."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "docs" / "flowcharts"

COLORS = {
    "bg": "#F8FAFC",
    "start_fill": "#E6F7EE",
    "start_edge": "#1E8449",
    "stop_fill": "#FDEDEC",
    "stop_edge": "#C0392B",
    "io_fill": "#EBF5FB",
    "io_edge": "#2471A3",
    "proc_fill": "#F4ECF7",
    "proc_edge": "#7D3C98",
    "dec_fill": "#FEF9E7",
    "dec_edge": "#B7950B",
    "text": "#1E293B",
    "line": "#334155",
    "yes": "#1E8449",
    "no": "#C0392B",
}


def setup_canvas(title, width=11.0, height=11.0, xlim=(0, 100), ylim=(0, 100)):
    """Create a styled matplotlib canvas with title."""
    fig, ax = plt.subplots(figsize=(width, height), dpi=180)
    fig.patch.set_facecolor(COLORS["bg"])
    ax.set_facecolor(COLORS["bg"])
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.axis("off")
    ax.text(
        (xlim[0] + xlim[1]) / 2,
        ylim[1] - 3.0,
        title,
        ha="center",
        va="center",
        fontsize=14.5,
        fontweight="bold",
        color="#0F172A",
    )
    return fig, ax


def draw_terminal(ax, x, y, w, h, text, kind="start"):
    """Draw a rounded Start/Stop capsule."""
    fill = COLORS["start_fill"] if kind == "start" else COLORS["stop_fill"]
    edge = COLORS["start_edge"] if kind == "start" else COLORS["stop_edge"]
    box = FancyBboxPatch(
        (x - w / 2, y - h / 2),
        w,
        h,
        boxstyle=f"round,pad=0.25,rounding_size={h / 2}",
        facecolor=fill,
        edgecolor=edge,
        linewidth=2.0,
    )
    ax.add_patch(box)
    ax.text(x, y, text, ha="center", va="center", fontsize=10, fontweight="bold", color=COLORS["text"])


def draw_process(ax, x, y, w, h, text):
    """Draw a rectangular process box."""
    box = FancyBboxPatch(
        (x - w / 2, y - h / 2),
        w,
        h,
        boxstyle="round,pad=0.2,rounding_size=0.9",
        facecolor=COLORS["proc_fill"],
        edgecolor=COLORS["proc_edge"],
        linewidth=1.8,
    )
    ax.add_patch(box)
    ax.text(x, y, text, ha="center", va="center", fontsize=9.5, color=COLORS["text"])


def draw_io(ax, x, y, w, h, text):
    """Draw a parallelogram Input/Output box."""
    skew = 2.2
    verts = [
        (x - w / 2 + skew, y + h / 2),
        (x + w / 2 + skew, y + h / 2),
        (x + w / 2 - skew, y - h / 2),
        (x - w / 2 - skew, y - h / 2),
    ]
    poly = Polygon(verts, closed=True, facecolor=COLORS["io_fill"], edgecolor=COLORS["io_edge"], linewidth=1.8)
    ax.add_patch(poly)
    ax.text(x, y, text, ha="center", va="center", fontsize=9.5, color=COLORS["text"])


def draw_decision(ax, x, y, w, h, text):
    """Draw a diamond decision node."""
    verts = [(x, y + h / 2), (x + w / 2, y), (x, y - h / 2), (x - w / 2, y)]
    poly = Polygon(verts, closed=True, facecolor=COLORS["dec_fill"], edgecolor=COLORS["dec_edge"], linewidth=1.8)
    ax.add_patch(poly)
    ax.text(x, y, text, ha="center", va="center", fontsize=9.0, fontweight="bold", color=COLORS["text"])


def draw_arrow(ax, points, label="", label_pos=None, label_color=None):
    """Draw a connected polyline ending with an arrowhead."""
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    if len(points) > 2:
        ax.plot(xs[:-1], ys[:-1], color=COLORS["line"], linewidth=1.6)
    ax.annotate(
        "",
        xy=points[-1],
        xytext=points[-2],
        arrowprops={"arrowstyle": "-|>,head_width=0.4,head_length=0.6", "color": COLORS["line"], "lw": 1.6},
    )
    if label and label_pos is not None:
        ax.text(
            label_pos[0],
            label_pos[1],
            label,
            ha="center",
            va="center",
            fontsize=9,
            fontweight="bold",
            color=label_color or COLORS["line"],
        )


def save_fig(fig, filename):
    """Save figure to docs/flowcharts and release memory."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / filename
    fig.savefig(path, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)
    return path


def generate_main_menu():
    fig, ax = setup_canvas("Flowchart 1: Main Program Menu Loop", width=12.0, height=11.0, xlim=(-4, 104), ylim=(0, 100))
    draw_terminal(ax, 50, 91, 20, 5.5, "START", "start")
    draw_process(ax, 50, 81, 34, 6.0, "Initialize library = []")
    draw_io(ax, 50, 70, 38, 6.5, "DISPLAY Menu Options (1-6)")
    draw_io(ax, 50, 59, 32, 6.0, "READ choice")
    draw_decision(ax, 50, 45, 30, 12, "choice in 1..5?")
    draw_process(ax, 84, 45, 28, 8.5, "Execute Selected\nLibrary Function")
    draw_decision(ax, 50, 29, 28, 11, "choice == 6?")
    draw_io(ax, 14, 29, 25, 7.5, "DISPLAY Invalid\nChoice Message")
    draw_io(ax, 50, 16, 32, 6.0, "DISPLAY Goodbye Message")
    draw_terminal(ax, 50, 6.5, 20, 5.5, "STOP", "stop")

    draw_arrow(ax, [(50, 88.0), (50, 84.3)])
    draw_arrow(ax, [(50, 77.7), (50, 73.5)])
    draw_arrow(ax, [(50, 66.5), (50, 62.3)])
    draw_arrow(ax, [(50, 55.7), (50, 51.0)])
    draw_arrow(ax, [(65.0, 45), (69.8, 45)], "Yes", (67.4, 47.6), COLORS["yes"])
    draw_arrow(ax, [(84, 49.5), (84, 70), (71.2, 70)])
    draw_arrow(ax, [(50, 39.0), (50, 34.5)], "No", (53.0, 36.8), COLORS["no"])
    draw_arrow(ax, [(36.0, 29), (28.7, 29)], "No", (32.4, 31.8), COLORS["no"])
    draw_arrow(ax, [(14, 33.0), (14, 70), (28.8, 70)])
    draw_arrow(ax, [(50, 23.5), (50, 19.3)], "Yes", (53.5, 21.6), COLORS["yes"])
    draw_arrow(ax, [(50, 12.7), (50, 9.5)])
    return save_fig(fig, "flowchart_01_main_menu.png")


def generate_add_book():
    fig, ax = setup_canvas("Flowchart 2: Add a New Book", width=12.0, height=11.5, xlim=(-4, 105), ylim=(0, 100))
    draw_terminal(ax, 50, 92, 20, 5.5, "START", "start")
    draw_io(ax, 50, 82, 30, 6.0, "READ book_id")
    draw_decision(ax, 50, 69, 34, 12, "book_id empty or\nalready exists?")
    draw_io(ax, 86, 69, 25, 7.5, "DISPLAY Book ID\nError Message")
    draw_io(ax, 50, 55, 38, 6.5, "READ title, author, total_copies")
    draw_decision(ax, 50, 41, 34, 12, "Fields non-empty &\ncopies > 0 integer?")
    draw_io(ax, 13, 41, 24, 7.5, "DISPLAY Validation\nError Message")
    draw_process(ax, 50, 27, 40, 6.5, "Create record (available = total)\n& append to library")
    draw_io(ax, 50, 16.5, 36, 6.0, "DISPLAY Book Added Successfully")
    draw_terminal(ax, 50, 6.5, 20, 5.5, "STOP", "stop")

    draw_arrow(ax, [(50, 89.0), (50, 85.3)])
    draw_arrow(ax, [(50, 78.7), (50, 75.0)])
    draw_arrow(ax, [(67.0, 69), (71.5, 69)], "Yes", (69.2, 71.8), COLORS["no"])
    draw_arrow(ax, [(86, 65.0), (86, 6.5), (60.3, 6.5)])
    draw_arrow(ax, [(50, 63.0), (50, 58.5)], "No", (53.0, 60.8), COLORS["yes"])
    draw_arrow(ax, [(50, 51.5), (50, 47.0)])
    draw_arrow(ax, [(33.0, 41), (27.2, 41)], "No", (30.1, 43.8), COLORS["no"])
    draw_arrow(ax, [(13, 37.0), (13, 6.5), (39.7, 6.5)])
    draw_arrow(ax, [(50, 35.0), (50, 30.5)], "Yes", (53.5, 32.8), COLORS["yes"])
    draw_arrow(ax, [(50, 23.5), (50, 19.8)])
    draw_arrow(ax, [(50, 13.2), (50, 9.5)])
    return save_fig(fig, "flowchart_02_add_book.png")


def generate_display_books():
    fig, ax = setup_canvas("Flowchart 3: Display All Books", width=11.5, height=10.5, xlim=(0, 108), ylim=(0, 100))
    draw_terminal(ax, 50, 91, 20, 5.5, "START", "start")
    draw_decision(ax, 50, 77, 30, 12, "Is library empty?")
    draw_io(ax, 88, 77, 26, 7.5, "DISPLAY \"No books\navailable in library\"")
    draw_io(ax, 50, 61, 36, 6.5, "DISPLAY Formatted Table Header")
    draw_decision(ax, 50, 46, 32, 12, "More books\nin library?")
    draw_io(ax, 50, 28, 40, 7.0, "DISPLAY Book ID, Title, Author,\nTotal & Available Copies")
    draw_terminal(ax, 50, 9, 20, 5.5, "STOP", "stop")

    draw_arrow(ax, [(50, 88.0), (50, 83.0)])
    draw_arrow(ax, [(65.0, 77), (72.8, 77)], "Yes", (68.9, 79.8), COLORS["no"])
    draw_arrow(ax, [(88, 73.0), (88, 9), (60.3, 9)])
    draw_arrow(ax, [(50, 71.0), (50, 64.5)], "No", (53.0, 67.8), COLORS["yes"])
    draw_arrow(ax, [(50, 57.5), (50, 52.0)])
    draw_arrow(ax, [(50, 40.0), (50, 31.8)], "Yes", (53.5, 36.0), COLORS["yes"])
    draw_arrow(ax, [(30.0, 28), (18, 28), (18, 46), (34.0, 46)])
    draw_arrow(ax, [(66.0, 46), (76, 46), (76, 16), (50, 16), (50, 12.0)], "No", (71.0, 48.8), COLORS["no"])
    return save_fig(fig, "flowchart_03_display_books.png")


def generate_search_book():
    fig, ax = setup_canvas("Flowchart 4: Search Book by ID or Title", width=13.0, height=11.5, xlim=(0, 132), ylim=(0, 100))
    draw_terminal(ax, 50, 92, 20, 5.5, "START", "start")
    draw_io(ax, 50, 82, 30, 6.0, "READ keyword")
    draw_decision(ax, 50, 69, 30, 11, "Is keyword empty?")
    draw_io(ax, 85, 69, 26, 7.0, "DISPLAY Empty\nKeyword Error")
    draw_process(ax, 50, 56, 36, 6.0, "matches = [], query = lower(keyword)")
    draw_decision(ax, 50, 43, 28, 11, "More books\nin library?")
    draw_decision(ax, 50, 27, 32, 12, "query == book_id OR\nquery in title?")
    draw_process(ax, 18, 27, 22, 6.5, "Append book\nto matches")
    draw_decision(ax, 82, 43, 24, 11, "matches\nnon-empty?")
    draw_io(ax, 82, 24, 22, 7.0, "DISPLAY Matching\nBooks Table")
    draw_io(ax, 110, 24, 22, 7.0, "DISPLAY \"No\nmatching book\"")
    draw_terminal(ax, 50, 6.5, 20, 5.5, "STOP", "stop")

    draw_arrow(ax, [(50, 89.0), (50, 85.3)])
    draw_arrow(ax, [(50, 78.7), (50, 74.5)])
    draw_arrow(ax, [(65.0, 69), (69.8, 69)], "Yes", (67.4, 71.8), COLORS["no"])
    draw_arrow(ax, [(98.0, 69), (127, 69), (127, 6.5), (60.3, 6.5)])
    draw_arrow(ax, [(50, 63.5), (50, 59.3)], "No", (53.0, 61.5), COLORS["yes"])
    draw_arrow(ax, [(50, 52.7), (50, 48.5)])
    draw_arrow(ax, [(50, 37.5), (50, 33.0)], "Yes", (53.5, 35.3), COLORS["yes"])
    draw_arrow(ax, [(34.0, 27), (29.3, 27)], "Yes", (31.7, 29.6), COLORS["yes"])
    draw_arrow(ax, [(18, 30.5), (18, 43), (36.0, 43)])
    draw_arrow(ax, [(50, 21.0), (50, 16.5), (8, 16.5), (8, 43), (36.0, 43)], "No", (53.0, 18.8), COLORS["no"])
    draw_arrow(ax, [(64.0, 43), (70.0, 43)], "No", (67.0, 45.6), COLORS["no"])
    draw_arrow(ax, [(82, 37.5), (82, 27.8)], "Yes", (85.5, 32.8), COLORS["yes"])
    draw_arrow(ax, [(82, 20.2), (82, 6.5), (60.3, 6.5)])
    draw_arrow(ax, [(94.0, 43), (110, 43), (110, 27.8)], "No", (102.0, 45.6), COLORS["no"])
    draw_arrow(ax, [(110, 20.2), (110, 6.5), (60.3, 6.5)])
    return save_fig(fig, "flowchart_04_search_book.png")


def generate_issue_book():
    fig, ax = setup_canvas("Flowchart 5: Issue a Book", width=11.5, height=11.0, xlim=(-4, 105), ylim=(0, 100))
    draw_terminal(ax, 50, 92, 20, 5.5, "START", "start")
    draw_io(ax, 50, 81, 32, 6.0, "READ book_id to issue")
    draw_decision(ax, 50, 67, 32, 12, "Book ID found\nin library?")
    draw_io(ax, 86, 67, 24, 7.5, "DISPLAY \"Book ID\nnot found\"")
    draw_decision(ax, 50, 49, 32, 12, "available_copies > 0?")
    draw_io(ax, 13, 49, 24, 7.5, "DISPLAY \"Book is\nout of stock\"")
    draw_process(ax, 50, 32, 38, 6.5, "available_copies = available_copies - 1")
    draw_io(ax, 50, 19, 36, 6.5, "DISPLAY Issue Confirmation\n& Updated Available Count")
    draw_terminal(ax, 50, 7.5, 20, 5.5, "STOP", "stop")

    draw_arrow(ax, [(50, 89.0), (50, 84.3)])
    draw_arrow(ax, [(50, 77.7), (50, 73.0)])
    draw_arrow(ax, [(66.0, 67), (71.8, 67)], "No", (68.9, 69.8), COLORS["no"])
    draw_arrow(ax, [(86, 63.0), (86, 7.5), (60.3, 7.5)])
    draw_arrow(ax, [(50, 61.0), (50, 55.0)], "Yes", (53.5, 58.0), COLORS["yes"])
    draw_arrow(ax, [(34.0, 49), (27.2, 49)], "No", (30.6, 51.8), COLORS["no"])
    draw_arrow(ax, [(13, 45.0), (13, 7.5), (39.7, 7.5)])
    draw_arrow(ax, [(50, 43.0), (50, 35.5)], "Yes", (53.5, 39.2), COLORS["yes"])
    draw_arrow(ax, [(50, 28.5), (50, 22.5)])
    draw_arrow(ax, [(50, 15.5), (50, 10.5)])
    return save_fig(fig, "flowchart_05_issue_book.png")


def generate_return_book():
    fig, ax = setup_canvas("Flowchart 6: Return a Book", width=11.5, height=11.0, xlim=(-4, 105), ylim=(0, 100))
    draw_terminal(ax, 50, 92, 20, 5.5, "START", "start")
    draw_io(ax, 50, 81, 32, 6.0, "READ book_id to return")
    draw_decision(ax, 50, 67, 32, 12, "Book ID found\nin library?")
    draw_io(ax, 86, 67, 24, 7.5, "DISPLAY \"Book ID\nnot found\"")
    draw_decision(ax, 50, 49, 34, 12, "available_copies <\ntotal_copies?")
    draw_io(ax, 13, 49, 24, 7.5, "DISPLAY \"All copies\nalready in library\"")
    draw_process(ax, 50, 32, 38, 6.5, "available_copies = available_copies + 1")
    draw_io(ax, 50, 19, 36, 6.5, "DISPLAY Return Confirmation\n& Updated Available Count")
    draw_terminal(ax, 50, 7.5, 20, 5.5, "STOP", "stop")

    draw_arrow(ax, [(50, 89.0), (50, 84.3)])
    draw_arrow(ax, [(50, 77.7), (50, 73.0)])
    draw_arrow(ax, [(66.0, 67), (71.8, 67)], "No", (68.9, 69.8), COLORS["no"])
    draw_arrow(ax, [(86, 63.0), (86, 7.5), (60.3, 7.5)])
    draw_arrow(ax, [(50, 61.0), (50, 55.0)], "Yes", (53.5, 58.0), COLORS["yes"])
    draw_arrow(ax, [(33.0, 49), (27.2, 49)], "No", (30.1, 51.8), COLORS["no"])
    draw_arrow(ax, [(13, 45.0), (13, 7.5), (39.7, 7.5)])
    draw_arrow(ax, [(50, 43.0), (50, 35.5)], "Yes", (53.5, 39.2), COLORS["yes"])
    draw_arrow(ax, [(50, 28.5), (50, 22.5)])
    draw_arrow(ax, [(50, 15.5), (50, 10.5)])
    return save_fig(fig, "flowchart_06_return_book.png")


def main():
    paths = [
        generate_main_menu(),
        generate_add_book(),
        generate_display_books(),
        generate_search_book(),
        generate_issue_book(),
        generate_return_book(),
    ]
    for path in paths:
        print(f"Generated: {path}")


if __name__ == "__main__":
    main()
