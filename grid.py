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
    def __init__(self, actors, nactor, probs, 
                 n = 10, nsteps = 100, random = False):
        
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
### SORTING AND ARRANGING ###
#Arrange actors, nactors, probs following the right conventions, if that is not already the case


### TIMESTEPPING ###
    def timestep(self):
        self.movement()
        self.consume_food()
        self.check_rules()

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

    def check_hunt(self):
        """Start from the bottom and then go up, lower indexes hunt first"""
        for i in range(1, self.n):
            if len(self.actors[i].prey) > 0: #predator
                

### PERFORM ACTIONS ###
    def movement(self):
        #TODO:add randomness?, both in which unoccupied cells get checked first, and also in what direction
        #each actor moves
        """Every actor moves, if possible, to an adjacent unoccupied cell, 
        lower indexes get higher priority, they are faster. Are usually prey."""
        y, x = np.where(self.indexes == 0) #Find all unoccupied cells
        #check surroundings
        for i in range(0, len(y)): #TODO: make this with vectors?
            (y0, x0) = (y[i], x[i])
            self.check_movement_order(x0, y0)

    def check_movement_order(self, x0, y0):
        surroundings = self.create_surroundings(x0, y0)
        move = False
        for i in range(1, len(self.actors)):
            if move is False and self.actors[i].moves is True: #check whether the actor is allowed to move
                #Pick out coordinates of lowest nearby indexes
                y, x = np.where(surroundings == i)
                if len(y) > 0 and len(x) > 0:
                    move = True
        #Pick a coordinate at random that will switch with (x0, y0):
        if move:
            m = len(y)
            r = rng.randint(0, m)
            xmove = x[r] 
            ymove = y[r]
            self.switch(x0, y0, xmove, ymove)

    def create_surroundings(self, x0, y0):
        """Create a matrix displaying the surrounding indexes of (x0, y0)
        make changes regarding hunting and movement in this one.
        Note: if we are not at border, we get a 3 by 3 matrix, but at border we may get 2 by 2, or 2 by 3 or 3 by 2"""
        #make sure we are not going out of bounds
        x_left = max(0, x0 - 1)
        x_right = min(x0 + 1, self.n)

        y_up= max(0, y0-1)
        y_down = min(y0 + 1, self.n)
        surroundings = self.indexes[y_up:y_down+1, x_left:x_right+1]

        return surroundings
    
    def switch(self, x0, y0, xmove, ymove):
        """Unoccupied cell in (x0, y0) switches places with actor in (xmove, ymove)"""
        index = self.indexes[ymove, xmove].copy()
        food = self.foods[ymove, xmove].copy()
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

            