import numpy as np
import numpy.random as rng
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.colors import ListedColormap, BoundaryNorm

class SimpleGrid:
    """
    Random movement, 
    all actors of the same type are identical, 
    binary food value; either 1(alive) or 0(dead)
    birth doesn't cost anything
    hunting doesn't award anything
    """
    def __init__(self, n, actors, nactor, probs, nsteps, random = False):
        #TODO: clean this up, add 0 in the beginning automatically?
        self.area = np.zeros((n + 1, n + 1)) #Matrix containg index of self.actors in each entry. Outer borders are empty.
        self.actors = actors #array containg actors of type Actor(), first actor is always 0, empty space
        self.nactor = nactor #array containing the number of each actor, first value is always the number of empty spaces
        
        self.nsteps = nsteps #number of timesteps
        self.n = n #sidelength of quadratic grid
        self.c = []
        for i in range(0, len(self.actors)):
            self.c.append(i)
        self.names = ["Empty space"]
        for i in range(1, len(self.actors)):
            self.names.append(self.actors[i].name)
        self.probs = probs

        #matrix containing all the actors, one entry is one coordinate
        #parameters for rules concerning:
        #movement
        #hunting
        #birth
        #start with actors in all squares?, or some empty?

        ### INITIALIZING GRID ###
        if random:
            self.initialize_random()

### PLACEMENT FUNCTIONS ###
    #Contain in class?

    def initialize_simple(self):
        """Place all actors, one after another"""
        i = 0
        p = 0
        x = 1
        y = 1
        while i <= len(self.actors) - 1:
            for x in range(1, self.n):
                for y in range(1, self.n):
                    amount = self.nactor[i]
                    if p > amount: 
                        i += 1
                        self.c.append(i)
                    p += 1
                    self.area[y, x] = i + 1

    def initialize_random(self):
        """place all the actors randomly on the grid, following """
        self.area = rng.choice(
                self.c,
                size=(self.n + 1, self.n + 1),
                p=self.probs)

    def initialize_packs(self):
        """Place all the actors in packs, iterate through the matrix, place first all actors of one type, then so on"""
        pass

### CHECKING OF RULES ###
    def check_rules(self):
        pass

    def check_alive(self, x, y):
        """Check if actor in cell exists, and then if it is dead, not needed"""
        index = self.area[y, x]
        if index > 0: #check not zero
            actor = self.actors[index]
            if actor.food < 0: 
                self.area[y, x] = 0 #it is dead

    def check_birth(self, x0, y0):
        """Check if zero cell has neigbours of the same type"""
        for x in range(x0-1, x0+2):
            for y in range(y0-1, y0+2):
                if x != x0 or y != 
        pass

### ANIMATION AND PLOTTING
    def plot_start(self):
        """Plot the starting configuration"""
        im = plt.imshow(self.area, cmap="tab10", vmin=0, vmax=len(self.actors), origin="lower")
        #create legend
        handles = [
        Patch(color=im.cmap(im.norm(i)), label=name)
        for i, name in enumerate(self.names)]
        plt.xlabel("x")
        plt.ylabel("y")
        plt.legend(handles=handles)
        plt.show()
        

    def animate(self):
        pass

            