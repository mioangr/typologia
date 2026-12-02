from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_FILE = PROJECT_ROOT / "Figures" / "Mathematics" / "unit-circle.svg"


def main():
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    theta = np.deg2rad(55)
    x = np.cos(theta)
    y = np.sin(theta)

    figure, axis = plt.subplots(figsize=(6, 6))
    axis.set_aspect("equal", adjustable="box")

    circle_angles = np.linspace(0, 2 * np.pi, 500)
    axis.plot(np.cos(circle_angles), np.sin(circle_angles), linewidth=2)

    axis.axhline(0, linewidth=1)
    axis.axvline(0, linewidth=1)

    axis.plot([0, x], [0, y], linewidth=2)
    axis.plot([x, x], [0, y], linestyle="--", linewidth=1.5)
    axis.plot([0, x], [y, y], linestyle=":", linewidth=1.2)

    axis.scatter([x], [y], zorder=5)
    axis.scatter([x], [0], zorder=5)
    axis.scatter([0], [y], zorder=5)

    axis.text(x + 0.04, y + 0.04, r"$(\cos\theta,\sin\theta)$")
    axis.text(x / 2, -0.10, r"$\cos\theta$", ha="center")
    axis.text(-0.12, y / 2, r"$\sin\theta$", va="center", rotation=90)
    axis.text(0.20, 0.06, r"$\theta$")

    axis.set_xlim(-1.25, 1.35)
    axis.set_ylim(-1.2, 1.25)
    axis.set_xlabel("x")
    axis.set_ylabel("y")
    axis.set_title("Unit circle – sine and cosine projections")
    axis.grid(True, alpha=0.2)

    figure.tight_layout()
    figure.savefig(OUTPUT_FILE, format="svg", bbox_inches="tight")
    plt.close(figure)
    print(f"Generated: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
