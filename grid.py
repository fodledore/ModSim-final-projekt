import numpy as np
import numpy.random as rng
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.colors import ListedColormap, BoundaryNorm

class Grid:
    """
    Rules, checked in the order they are written.
    1. 
    """
    def __init__(self, n, actors, nactor, probs, nsteps, random = False):
        ### REMEMBER: All collections of things are numpy arrays!

        #TODO: clean this up, add 0 in the beginning automatically?
        self.indexes = np.zeros((n, n)) #Matrix containg index of self.actors in each entry.
        self.foods = -1 * np.ones((n, n)) #Matrix containing the amount of food stored that each actor has in each entry, -1 means unoccupied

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
        self.max_consumes = 0
        for i in range(1, len(self.actors)):
            self.max_consumes = max(self.max_consumes, self.actors[i].consumes)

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
        pass

    def initialize_random(self):
        """place all the actors randomly on the grid, with their food being birth_food """
        self.indexes = rng.choice(
                self.c,
                size=(self.n, self.n),
                p=self.probs)
        #TODO: do woth nonzero instead
        for x in range(0, self.n):
            for y in range(0, self.n):
                if self.indexes[y, x] > 0:
                    actor = self.actors[self.indexes[y, x]]
                    self.foods[y, x] = actor.birth_food

    def initialize_packs(self):
        """Place all the actors in packs, iterate through the matrix, place first all actors of one type, then so on"""
        pass

### CHECKING OF RULES ###
    def check_rules(self):
        pass

    def check_alive(self):
        """Check if actor in cell exists, and then if it is dead, meaning that its food is zero"""
        y, x = np.where(self.foods == 0)
        self.foods[y, x] = -1
        self.indexes[y, x] = 0

### PERFORM ACTIONS ###
    def movement(self):
        #TODO:add randomness?, both in which unoccupied cells get checked first, and also in what direction
        #each actor moves
        """Every actor moves, if possible, to an adjacent unoccupied cell, 
        lower indexes get higher priority, they are faster. Are usually prey."""
        y, x = np.where(self.indexes == 0) #Find all unoccupied cells
        #check surroundings
        for x0 in x:
            for y0 in y:
                self.check_movement(x0, y0)
    
    def check_movement(self, x0, y0):
        """Check if an unoccupied cell has a nearby actor, """
        move = False
        for x in [x0 - 1, x0 + 1]:
            for y in [y0 - 1, y0 + 1]:
                try: #add code to account for if we are at border
                    index = self.indexes[y, x]
                    if index > 0: #TODO:make this nicer
                        lowest_index = index
                        (xmove, ymove) = (x, y)
                        move = True
                        if lowest_index < lowest_index:
                            (xmove, ymove) = (x, y)
                            move = True
                except IndexError:
                    pass
        if move: #Switch places with unoccupied cell and occupied cell:
            self.switch(x0, y0, xmove, ymove)

    def check_movement_improved(self, x0, y0):
        try:
            surroundings = self.indexes[y0 - 1, y0 + 2, x0 - 1, y0 + 2]
            for i in range(1, len(self.actors)):
                np.where(surroundings == i)
        except IndexError:


    
    def switch(self, x0, y0, xmove, ymove):
        """Unoccupied cell in (x0, y0) switches places with actor in (xmove, ymove)"""
        index = self.indexes[ymove, xmove]
        food = self.foods[ymove, xmove]
        #actor moves
        self.indexes[y0, x0] = index
        self.foods[y0, x0] = food
        #unoccupied cell moves
        self.indexes[ymove, xmove] = 0
        self.foods[ymove, xmove] = -1

    def consume_food(self):
        """Every actor consumes food"""
        for i in range(1, len(self.actors)): #Skip first index
            y, x = np.where(self.indexes == i)
            actor = self.actors[i]
            self.foods[y, x] = self.foods[y, x] - actor.consumes
            #TODO:make this more effective
            y, x = np.where(self.foods < - 1) #May happen that an actor consumes food so it has negative
            self.foods[y, x] = 0

### ANIMATION AND PLOTTING
    def plot_indexes(self):
        """Plot the configuration"""
        im = plt.imshow(self.indexes, cmap="tab10", vmin=0, vmax=len(self.actors), origin="lower")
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

            