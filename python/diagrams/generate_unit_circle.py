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


def draw_text(
    axis: matplotlib.axes.Axes,
    x: float,
    y: float,
    text: str,
    color: str = LINE_COLOR,
    ha: Literal["left", "center", "right"] = "center",
    va: Literal["top", "center", "bottom"] = "center",
) -> None:
    axis.text(
        x,
        y,
        text,
        color=color,
        ha=ha,
        va=va,
        bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.75},
    )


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
    draw_text(axis, -1.06, -0.08, "-1", ha="right", va="top")
    draw_text(axis, 1.06, -0.08, "1", ha="left", va="top")
    draw_text(axis, -0.08, -0.08, "0", ha="right", va="top")
    draw_text(axis, -0.08, 1.06, "1", ha="right", va="bottom")
    draw_text(axis, -0.08, -1.06, "-1", ha="right", va="top")

    return figure, axis


def draw_projection(
    axis: matplotlib.axes.Axes,
    theta: float,
    projection_axis: Literal["x", "y"],
    label: str,
    color: str,
    offset: float = 0,
) -> None:
    x = math.cos(theta)
    y = math.sin(theta)

    if projection_axis == "x":
        start = (0, offset)
        end = (x, offset)
        axis.plot(
            [x, end[0]],
            [y, end[1]],
            color=color,
            linestyle="--",
            linewidth=LINE_WIDTH,
            zorder=3,
        )
        point_is_above_projection = y >= offset
        if offset != 0:
            label_x = x + (0.1 if x >= 0 else -0.1)
            label_y = offset + (0.12 if offset > 0 else -0.12)
            label_ha = "left" if x >= 0 else "right"
            label_va = "bottom" if offset > 0 else "top"
        elif x < 0 and not point_is_above_projection:
            label_x = 0.12
            label_y = offset - 0.32
            label_ha = "left"
            label_va = "top"
        else:
            label_x = x
            label_y = offset + (-0.14 if point_is_above_projection else 0.14)
            label_ha = "right" if x >= 0 else "left"
            label_va = "top" if point_is_above_projection else "bottom"
    else:
        start = (offset, 0)
        end = (offset, y)
        axis.plot(
            [x, end[0]],
            [y, end[1]],
            color=color,
            linestyle="--",
            linewidth=LINE_WIDTH,
            zorder=3,
        )
        point_is_right_of_projection = x >= offset
        label_x = offset + (-0.08 if point_is_right_of_projection else 0.08)
        label_y = y
        label_ha = "right" if point_is_right_of_projection else "left"
        label_va = "center"

    axis.annotate(
        "",
        xy=end,
        xytext=start,
        arrowprops={
            "arrowstyle": "->",
            "color": color,
            "linewidth": VECTOR_WIDTH,
            "mutation_scale": 11,
            "shrinkA": 0,
            "shrinkB": 0,
        },
    )
    draw_text(
        axis,
        label_x,
        label_y,
        label,
        color,
        ha=label_ha,
        va=label_va,
    )


def draw_point_and_projections(
    axis: matplotlib.axes.Axes, theta: float
) -> None:
    x = math.cos(theta)
    y = math.sin(theta)

    draw_argument_on_circle(axis, theta, r"$\theta$", LINE_COLOR, 0.28, "--")
    draw_projection(axis, theta, "x", r"$\cos\theta$", X_VECTOR_COLOR)
    draw_projection(axis, theta, "y", r"$\sin\theta$", Y_VECTOR_COLOR)
    draw_text(axis, x + 0.04, y + 0.04, r"$(\cos\theta,\sin\theta)$")


def draw_argument_on_circle(
    axis: matplotlib.axes.Axes,
    theta: float,
    label: str,
    color: str,
    arc_radius: float,
    ray_linestyle: str,
) -> None:
    x = math.cos(theta)
    y = math.sin(theta)
    axis.plot(
        [0, x],
        [0, y],
        color=color,
        linewidth=VECTOR_WIDTH,
        linestyle=ray_linestyle,
    )

    steps = max(2, int(abs(theta) * 40))
    arc_angles = [theta * index / steps for index in range(steps + 1)]
    arc_x = [arc_radius * math.cos(angle) for angle in arc_angles]
    arc_y = [arc_radius * math.sin(angle) for angle in arc_angles]
    axis.plot(arc_x, arc_y, color=color, linewidth=VECTOR_WIDTH)
    axis.annotate(
        "",
        xy=(arc_x[-1], arc_y[-1]),
        xytext=(arc_x[-2], arc_y[-2]),
        arrowprops={
            "arrowstyle": "->",
            "color": color,
            "linewidth": VECTOR_WIDTH,
            "mutation_scale": 10,
        },
    )

    label_angle = theta / 2
    label_radius = arc_radius + 0.16
    draw_text(
        axis,
        label_radius * math.cos(label_angle),
        label_radius * math.sin(label_angle),
        label,
        color,
        ha="center",
        va="center",
    )
    axis.scatter([x], [y], color=color, zorder=5)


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
    first_arc_radius = 0.28
    second_arc_radius = 0.38

    draw_argument_on_circle(
            axis,
            first_angle,
            first_label,
            IDENTITY_COLORS[0],
            first_arc_radius,
            "--",
        )
    draw_argument_on_circle(
            axis,
            second_angle,
            second_label,
            IDENTITY_COLORS[1],
            second_arc_radius,
            "-",
        )
    first_projection_coordinate = (
            math.cos(first_angle) if projection_axis == "x" else math.sin(first_angle)
        )
    second_projection_coordinate = (
            math.cos(second_angle) if projection_axis == "x" else math.sin(second_angle)
        )
    projections_overlap = math.isclose(
            first_projection_coordinate, second_projection_coordinate, abs_tol=1e-9
        )
    projection_offsets = (0.035, -0.035) if projections_overlap else (0, 0)
    draw_projection(
            axis,
            first_angle,
            projection_axis,
            first_projection,
            IDENTITY_COLORS[0],
            projection_offsets[0],
        )
    draw_projection(
            axis,
            second_angle,
            projection_axis,
            second_projection,
            IDENTITY_COLORS[1],
            projection_offsets[1],
        )

    figure.tight_layout()
    figure.savefig( str(OUTPUT_FILE.parent / filename), 
                    format="svg", 
                    bbox_inches="tight" )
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
