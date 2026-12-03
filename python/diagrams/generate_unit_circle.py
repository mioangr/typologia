import math
import pathlib
from typing import Literal

import matplotlib.axes
import matplotlib.figure
import matplotlib.pyplot


PROJECT_ROOT: pathlib.Path = pathlib.Path(__file__).resolve().parents[2]
OUTPUT_FILE: pathlib.Path = PROJECT_ROOT / "Figures" / "Mathematics" / "unit-circle.svg"
LINE_COLOR: str = "#808080"
LINE_WIDTH: float = 0.75
X_VECTOR_COLOR: str = "#1f77b4"
Y_VECTOR_COLOR: str = "#2ca02c"
VECTOR_WIDTH: float = 1.5
IDENTITY_SIDE: float = 3.8
IDENTITY_ANGLE: float = math.radians(55)
IDENTITY_COLORS: tuple[str, str] = ("#1f77b4", "#d62728")


def create_unit_circle(
    side: float,
) -> tuple[matplotlib.figure.Figure, matplotlib.axes.Axes]:
    figure, axis = matplotlib.pyplot.subplots(figsize=(side, side))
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
    axis.set_xticks([])
    axis.set_yticks([])
    axis.text(-1.06, -0.08, "-1", ha="right", va="top", color=LINE_COLOR)
    axis.text(1.06, -0.08, "1", ha="left", va="top", color=LINE_COLOR)
    axis.text(-0.08, -0.08, "0", ha="right", va="top", color=LINE_COLOR)
    axis.text(-0.08, 1.06, "1", ha="right", va="bottom", color=LINE_COLOR)
    axis.text(-0.08, -1.06, "-1", ha="right", va="top", color=LINE_COLOR)

    return figure, axis


def draw_point_and_projections( axis: matplotlib.axes.Axes, 
                               theta: float) -> None:
    x = math.cos(theta)
    y = math.sin(theta)

    axis.plot([0, x], [0, y], color=LINE_COLOR, linewidth=LINE_WIDTH)
    axis.plot(
        [x, x],
        [y, 0],
        color=X_VECTOR_COLOR,
        linestyle="--",
        linewidth=LINE_WIDTH,
    )
    axis.plot(
        [x, 0],
        [y, y],
        color=Y_VECTOR_COLOR,
        linestyle="--",
        linewidth=LINE_WIDTH,
    )

    axis.annotate(
        "",
        xy=(x, 0),
        xytext=(0, 0),
        arrowprops={
            "arrowstyle": "->",
            "color": X_VECTOR_COLOR,
            "linewidth": VECTOR_WIDTH,
            "mutation_scale": 11,
            "shrinkA": 0,
            "shrinkB": 0,
        },
    )
    axis.annotate(
        "",
        xy=(0, y),
        xytext=(0, 0),
        arrowprops={
            "arrowstyle": "->",
            "color": Y_VECTOR_COLOR,
            "linewidth": VECTOR_WIDTH,
            "mutation_scale": 11,
            "shrinkA": 0,
            "shrinkB": 0,
        },
    )

    axis.scatter([x], [y], color=LINE_COLOR, zorder=5)
    axis.scatter(
        [x],
        [0],
        facecolors="none",
        edgecolors=X_VECTOR_COLOR,
        linewidths=LINE_WIDTH,
        zorder=5,
    )
    axis.scatter(
        [0],
        [y],
        facecolors="none",
        edgecolors=Y_VECTOR_COLOR,
        linewidths=LINE_WIDTH,
        zorder=5,
    )
    axis.text(x + 0.04, y + 0.04, "(συν θ, ημ θ)")
    axis.text(x / 2, -0.1, "συν θ", ha="center", color=X_VECTOR_COLOR)
    axis.text(-0.12, y / 2, "ημ θ", va="center", rotation=90, color=Y_VECTOR_COLOR)
    axis.text(0.2, 0.06, r"$\theta$")


def draw_argument_on_circle(
        axis: matplotlib.axes.Axes,
        theta: float,
        label: str,
        color: str,) -> None:
    x = math.cos(theta)
    y = math.sin(theta)
    axis.plot([0, x], [0, y], color=color, linewidth=VECTOR_WIDTH)

    arc_radius = 0.28
    steps = max(2, int(abs(theta) * 40))
    arc_angles = [theta * index / steps for index in range(steps + 1)]
    arc_x = [arc_radius * math.cos(angle) for angle in arc_angles]
    arc_y = [arc_radius * math.sin(angle) for angle in arc_angles]
    axis.plot(arc_x, arc_y, color=color, linewidth=VECTOR_WIDTH)
    axis.annotate(
        "",
        xy=(arc_x[-1], arc_y[-1]),
        xytext=(arc_x[-2], arc_y[-2]),
        arrowprops={"arrowstyle": "->", "color": color, "linewidth": VECTOR_WIDTH},
        )

    label_angle = theta / 2
    axis.text(
        0.43 * math.cos(label_angle),
        0.43 * math.sin(label_angle),
        label,
        ha="center",
        va="center",
        color=color,
        )
    axis.scatter([x], [y], color=color, zorder=5)


def draw_projection(
        axis: matplotlib.axes.Axes,
        theta: float,
        projection_axis: Literal["x", "y"],
        label: str,
        color: str,
        ) -> None:
    x = math.cos(theta)
    y = math.sin(theta)

    if projection_axis == "x":
        axis.plot([x, x], [0, y], color=color, linestyle="--", linewidth=LINE_WIDTH)
        axis.scatter([x], [0], color=color, zorder=5)
        axis.text(
            x,
            -0.16 if y >= 0 else -0.29,
            label,
            ha="center",
            va="top",
            color=color,
        )
    else:
        axis.plot([0, x], [y, y], color=color, linestyle="--", linewidth=LINE_WIDTH)
        axis.scatter([0], [y], color=color, zorder=5)
        axis.text(
            0.08,
            y,
            label,
            ha="left",
            va="center",
            color=color,
        )


def save_identity_pair(
    filename: str,
    first_angle: float,
    first_label: str,
    second_angle: float,
    second_label: str,
    projection_axis: Literal["x", "y"],
    first_projection: str,
    second_projection: str,
) -> None:
    figure, axis = create_unit_circle(IDENTITY_SIDE)

    draw_argument_on_circle(
        axis, first_angle, first_label, IDENTITY_COLORS[0]
    )
    draw_argument_on_circle(
        axis, second_angle, second_label, IDENTITY_COLORS[1]
    )
    draw_projection(
        axis, first_angle, projection_axis, first_projection, IDENTITY_COLORS[0]
    )
    draw_projection(
        axis, second_angle, projection_axis, second_projection, IDENTITY_COLORS[1]
    )

    figure.tight_layout()
    figure.savefig(
        str(OUTPUT_FILE.parent / filename), format="svg", bbox_inches="tight"
    )
    matplotlib.pyplot.close(figure)


def generate_identity_diagrams() -> None:
    phi = IDENTITY_ANGLE
    save_identity_pair(
        "unit-circle-sine-reflection.svg",
        phi,
        r"$\varphi$",
        -phi,
        r"$-\varphi$",
        "y",
        r"$\sin\varphi$",
        r"$\sin(-\varphi)$",
    )
    save_identity_pair(
        "unit-circle-sine-opposite.svg",
        phi,
        r"$\varphi$",
        phi + math.pi,
        r"$\varphi+\pi$",
        "y",
        r"$\sin\varphi$",
        r"$\sin(\varphi+\pi)$",
    )
    save_identity_pair(
        "unit-circle-cosine-reflection.svg",
        phi,
        r"$\varphi$",
        -phi,
        r"$-\varphi$",
        "x",
        r"$\cos\varphi$",
        r"$\cos(-\varphi)$",
    )
    save_identity_pair(
        "unit-circle-cosine-opposite.svg",
        phi,
        r"$\varphi$",
        phi + math.pi,
        r"$\varphi+\pi$",
        "x",
        r"$\cos\varphi$",
        r"$\cos(\varphi+\pi)$",
    )

    figure, axis = create_unit_circle(IDENTITY_SIDE)
    draw_point_and_projections(axis, phi)
    figure.tight_layout()
    figure.savefig(
        str(OUTPUT_FILE.parent / "unit-circle-pythagorean.svg"),
        format="svg",
        bbox_inches="tight",
    )
    matplotlib.pyplot.close(figure)


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    figure, axis = create_unit_circle(6)
    draw_point_and_projections(axis, math.radians(55))

    figure.tight_layout()
    figure.savefig(str(OUTPUT_FILE), format="svg", bbox_inches="tight")
    matplotlib.pyplot.close(figure)
    generate_identity_diagrams()
    print(f"Generated: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
