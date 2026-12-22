
from pathlib import Path

import matplotlib.pyplot as plt

from src.generator import generate_points


def plot_points(points, save_path):
    x, y = zip(*points)

    fig, ax = plt.subplots(figsize=(7, 7))

    ax.scatter(x, y, s=20)
    ax.set_title(f"Random Point Set (n={len(points)})")
    ax.set_xlabel("X Coordinate")
    ax.set_ylabel("Y Coordinate")
    ax.set_aspect("equal")
    ax.grid(alpha=0.3)

    save_path = Path(save_path)
    save_path.parent.mkdir(parents=True, exist_ok=True)

    fig.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def plot_polygon(polygon, area, save_path, algorithm):
    closed_polygon = list(polygon) + [polygon[0]]
    x, y = zip(*closed_polygon)

    fig, ax = plt.subplots(figsize=(7, 7))

    ax.plot(x, y, marker="o")
    ax.fill(x, y, alpha=0.15)

    ax.set_title(
        f"{algorithm}\nn={len(polygon)}, Area={area:.2f}"
    )
    ax.set_xlabel("X Coordinate")
    ax.set_ylabel("Y Coordinate")
    ax.set_aspect("equal")
    ax.grid(alpha=0.3)

    save_path = Path(save_path)
    save_path.parent.mkdir(parents=True, exist_ok=True)

    fig.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    for n in [10, 50, 100, 500]:
        points = generate_points(n, seed=42)

        plot_points(
            points,
            f"results/plots/random_points_{n}.png"
        )

        print(f"Generated plot for n={n}")
