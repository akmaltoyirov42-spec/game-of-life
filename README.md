# conway's game of life

the Game of Life isn't really a game — it's a grid of cells that live or die by **4 tiny rules**, and somehow those rules produce moving gliders, "guns", and patterns that look almost alive. i built it in numpy because i wanted to actually watch it happen.

## the gosper glider gun

a pattern that keeps firing little gliders across the screen — forever:

![glider gun](images/glider_gun.gif)

## random soup settling down

start with random noise and let the rules run — it calms into stable blocks, blinkers, and the odd glider:

![random soup](images/random_soup.gif)

## the rules (that's genuinely all of them)

- a **live** cell with **2 or 3** live neighbors survives
- a **dead** cell with **exactly 3** live neighbors comes alive
- everything else dies or stays dead

that's it. everything above comes from those 4 lines.

## the one neat trick

instead of looping over every cell and checking its 8 neighbors one by one, i shift the whole grid in all 8 directions with `np.roll` and add them up — that counts every cell's neighbors at the same time. way faster, and it's the whole reason it animates smoothly.

```python
def step(grid):
    neighbors = sum(np.roll(np.roll(grid, i, 0), j, 1)
                    for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0))
    return ((neighbors == 3) | ((grid == 1) & (neighbors == 2))).astype(np.uint8)
```

## run it

```bash
git clone https://github.com/akmaltoyirov42-spec/game-of-life.git
cd game-of-life
pip install -r requirements.txt

python life.py          # saves the GIFs into images/
# or open explore.ipynb for an interactive animation
```

## what's next

- add more famous patterns (pulsar, pentomino, spaceships)
- let the user draw a starting pattern by clicking
- make the grid wrap-around vs. bounded and compare
- speed it up with scipy's `convolve2d` for the neighbor count
