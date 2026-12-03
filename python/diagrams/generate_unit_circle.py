import math
import pathlib

import matplotlib.axes
import matplotlib.figure
import matplotlib.pyplot


PROJECT_ROOT: pathlib.Path = pathlib.Path(__file__).resolve().parents[2]
OUTPUT_FILE: pathlib.Path = PROJECT_ROOT / "Figures" / "Mathematics" / "unit-circle.svg"
LINE_COLOR: str = "#808080"
LINE_WIDTH: float = 0.75


def create_unit_circle() -> tuple[matplotlib.figure.Figure, matplotlib.axes.Axes]:
    figure, axis = matplotlib.pyplot.subplots(figsize=(6, 6))
    axis.set_aspect("equal", adjustable="box")
    axis.set_xlim(-1.2, 1.2)
    axis.set_ylim(-1.2, 1.2)

    circle_angles = [2 * math.pi * index / 500 for index in range(501)]
    axis.plot(
        [math.cos(angle) for angle in circle_angles],
        [math.sin(angle) for angle in circle_angles],
        color=LINE_COLOR,
        linewidth=LINE_WIDTH,
    )

    axis.spines["left"].set_position(("data", 0))
    axis.spines["bottom"].set_position(("data", 0))
    axis.spines["left"].set_color(LINE_COLOR)
    axis.spines["bottom"].set_color(LINE_COLOR)
    axis.spines["left"].set_linewidth(LINE_WIDTH)
    axis.spines["bottom"].set_linewidth(LINE_WIDTH)
    axis.spines["top"].set_visible(False)
    axis.spines["right"].set_visible(False)
    axis.set_xticks([-1, 0, 1], labels=["-1", "0", "1"])
    axis.set_yticks([-1, 0, 1], labels=["-1", "", "1"])
    axis.tick_params(axis="both", colors=LINE_COLOR, length=0)

    return figure, axis


def draw_point_and_projections(
    axis: matplotlib.axes.Axes, theta: float
) -> None:
    x = math.cos(theta)
    y = math.sin(theta)

    axis.plot([0, x], [0, y], color=LINE_COLOR, linewidth=LINE_WIDTH)

    arrow_properties = {
        "arrowstyle": "->",
        "color": LINE_COLOR,
        "linewidth": LINE_WIDTH,
        "shrinkA": 0,
        "shrinkB": 0,
    }
    axis.annotate("", xy=(x, 0), xytext=(0, 0), arrowprops=arrow_properties)
    axis.annotate("", xy=(0, y), xytext=(0, 0), arrowprops=arrow_properties)

    axis.scatter([x, x, 0], [y, 0, y], color=LINE_COLOR, zorder=5)
    axis.text(x + 0.04, y + 0.04, "(συν θ, ημ θ)")
    axis.text(x / 2, -0.1, "συν θ", ha="center", color=LINE_COLOR)
    axis.text(-0.12, y / 2, "ημ θ", va="center", rotation=90, color=LINE_COLOR)
    axis.text(0.2, 0.06, r"$\theta$")


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    figure, axis = create_unit_circle()
    draw_point_and_projections(axis, math.radians(55))

    figure.tight_layout()
    figure.savefig(str(OUTPUT_FILE), format="svg", bbox_inches="tight")
    matplotlib.pyplot.close(figure)
    print(f"Generated: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
