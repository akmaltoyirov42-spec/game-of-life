"""
Conway's Game of Life in numpy. run this to save animated GIFs into images/.

the rules (that's all there is):
  - a live cell with 2 or 3 live neighbors survives
  - a dead cell with exactly 3 live neighbors becomes alive
  - everything else dies / stays dead
"""
import numpy as np
from PIL import Image
from pathlib import Path

IMG = Path(__file__).parent / "images"
IMG.mkdir(exist_ok=True)


def step(grid):
    """advance the whole board one generation."""
    neighbors = sum(np.roll(np.roll(grid, i, 0), j, 1)
                    for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0))
    return ((neighbors == 3) | ((grid == 1) & (neighbors == 2))).astype(np.uint8)


def gosper_gun(h=50, w=80):
    """the Gosper glider gun — a pattern that keeps firing gliders forever."""
    g = np.zeros((h, w), np.uint8)
    cells = [(5, 1), (5, 2), (6, 1), (6, 2), (5, 11), (6, 11), (7, 11), (4, 12),
             (8, 12), (3, 13), (9, 13), (3, 14), (9, 14), (6, 15), (4, 16), (8, 16),
             (5, 17), (6, 17), (7, 17), (6, 18), (3, 21), (4, 21), (5, 21), (3, 22),
             (4, 22), (5, 22), (2, 23), (6, 23), (1, 25), (2, 25), (6, 25), (7, 25),
             (3, 35), (4, 35), (3, 36), (4, 36)]
    for r, c in cells:
        g[r, c] = 1
    return g


def to_image(grid, scale=8):
    """turn a 0/1 grid into a black-on-white image."""
    pixels = (1 - grid) * 255
    img = Image.fromarray(pixels.astype(np.uint8), 'L')
    img = img.resize((grid.shape[1] * scale, grid.shape[0] * scale), Image.NEAREST)
    return img.convert('P')


def make_gif(grid, name, generations=150, duration=90, scale=8):
    frames = []
    for _ in range(generations):
        frames.append(to_image(grid, scale))
        grid = step(grid)
    frames[0].save(IMG / f"{name}.gif", save_all=True,
                   append_images=frames[1:], duration=duration, loop=0)
    print(f"saved {name}.gif ({generations} frames)")


if __name__ == "__main__":
    make_gif(gosper_gun(), "glider_gun")

    np.random.seed(7)
    soup = (np.random.rand(60, 80) < 0.25).astype(np.uint8)
    make_gif(soup, "random_soup", generations=120, scale=7)
    print("done - check the images/ folder")
