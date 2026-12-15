from grid import Grid
from actor import Actor
import numpy as np

def main():
    move = Actor(name = "moves", birth_food=2, consumes = 2)
    brush = Actor(name = "plant", birth_food=1, consumes = 1, moves=False)
    actors = np.array([1, move, brush])
    nactor = np.array([5])
    probs = np.array([0.5, 0.25, 0.25])
    grid = Grid(n=10, actors=actors, nactor=nactor, nsteps=10, probs=probs, random=True)
    first = grid.indexes.copy()
    grid.plot_indexes()
    grid.movement()
    second = grid.indexes.copy()
    print(np.array_equal(first, second))
    grid.plot_indexes()


### SIMPLE TESTS ###
def test_stationary():
    stationary = Actor(name = "stationary", moves = False)
    actors = np.array([0, stationary])
    nactor = np.array([5])
    probs = np.array([0.5, 0.5])
    grid = Grid(n=4, actors = actors, nactor=nactor, probs=probs, random=True)
    grid.plot_indexes()
    grid.movement()
    grid.plot_indexes()

test_stationary()