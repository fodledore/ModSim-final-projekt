import numpy as np
import numpy.random as rng
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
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
        self.n = n #sidelength of quadratic grid
        #TODO: clean this up, add 0 in the beginning automatically?
        self.indexes = np.zeros((self.n, self.n)) #Matrix containg index of self.actors in each entry.
        self.new_indexes = np.zeros((self.n, self.n))

        self.foods = -1 * np.ones((self.n, self.n)) #Matrix containing the amount of food stored that each actor has in each entry, -1 means unoccupied
        self.new_foods = -1 * np.ones((self.n, self.n))

        self.moved = np.zeros((self.n, self.n), dtype=bool) #Matrix containing True in a cell if the actor in that cell has moved, False if not

        self.actors = actors #array containg actors of type Actor(), first actor is always 0, empty space
        self.nactor = nactor #array containing the number of each actor, first value is always the number of empty spaces
        self.nsteps = nsteps #number of timesteps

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
        #Storing of states
        self.time = 0
        self.indexes_states = []
        self.foods_states = []
        self.times = []

        ### INITIALIZING GRID ###
        if random:
            self.initialize_random()
        self.fig, ax = plt.subplots()
        self.im = self.draw_start()
        self.indexes_states.append(self.indexes)
        self.foods_states.append(self.foods)
        self.times.append(self.time)

### SORTING AND ARRANGING ###
#Arrange actors, nactors, probs following the right conventions, if that is not already the case
### RUNNING###

    def run(self):
        """Run the simulation and store the states."""
        for i in range(0, self.nsteps):
            print(self.time)
            self.timestep()

    def run_animate(self):
        """Run the simulation and animate every timestep"""
        self.animation = FuncAnimation(fig=self.fig, 
                                       func=self.update, 
                                       interval = 100, 
                                       frames = 300)
        plt.show()

    def update(self, frame):
        self.timestep()
        self.im.set_data(self.indexes)
        print(self.time)
        return self.im,

### TIMESTEPPING ###
    def timestep(self):
        """Make one step in time"""
        self.movement()
        self.consume_food()
        self.check_rules()
        #self.check_rules()
        #store states
        self.time += 1
        self.indexes_states.append(self.indexes)
        self.foods_states.append(self.foods)
        self.times.append(self.time)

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
        self.new_indexes = self.indexes.copy()
        #TODO: do woth nonzero instead
        for x in range(0, self.n):
            for y in range(0, self.n):
                if self.indexes[y, x] > 0:
                    actor = self.actors[self.indexes[y, x]]
                    self.foods[y, x] = actor.birth_food
        self.new_foods = self.foods.copy()

    def initialize_packs(self):
        """Place all the actors in packs, iterate through the matrix, place first all actors of one type, then so on"""
        pass

### CHECKING OF RULES ###
    def check_rules(self):
        self.birth_all()
        self.hunt_all()
        self.check_alive()

    def check_alive(self): #TODO: do this at the same time when consuming?
        """Check if actor in cell exists, and then if it is dead, meaning that its food is zero"""
        y, x = np.where(self.foods == 0)
        self.foods[y, x] = -1
        self.indexes[y, x] = 0

    def birth_all(self):
        pass

    def hunt_all(self):
        #TODO: add randomness in selecting of indexes?, what is wrong here?
        """All actors hunt, lower indexes hunt first"""
        for i in range(1, len(self.actors)):
            if len(self.actors[i].prey) > 0: #predator
                y_vecpred, x_vecpred = np.where(self.indexes == i) #find predators
                predator = self.actors[i]
                hunt = False
                for j in range(0, len(y_vecpred)):
                    (xpred, ypred) = (x_vecpred[j], y_vecpred[j])
                    #create surroundings of predator
                    indexes_surroundings = self.create_surroundings(xpred, ypred, self.indexes)
                    foods_surroundings = self.create_surroundings(xpred, ypred, self.foods)
                    #predators indeces in surroundings
                    (xmiddle, ymiddle) = self.middle_index(indexes_surroundings, x0=xpred, y0=ypred)
                    for prey_index in predator.prey:
                        if hunt is False:
                            y, x = np.where(indexes_surroundings == prey_index)
                            if len(y) > 0:
                                hunt = True #not needed
                    if hunt:
                        r = rng.randint(0, len(y))
                        (xprey, yprey) = (x[r], y[r])
                        print((xprey, yprey))
                        self.eat(xmiddle, ymiddle, xprey, yprey, indexes_surroundings, foods_surroundings)

#TODO:This gets prey to have index zero for some reason, and sometimes indexes_surroundings[yprey, xprey] is out of bounds
#TODO: redo everything?
    def eat(self, xpred, ypred, xprey, yprey, indexes_surroundings, foods_surroundings): 
        """predator at (xpred, ypred) eats prey at (xprey, yprey). Coordinates are based in predator and preys positions
        in surroundings, sliced view of foods and indexes. """
        #save
        index_prey = indexes_surroundings[yprey, xprey].copy()
        food_prey = foods_surroundings[yprey, xprey].copy()
        prey = self.actors[index_prey]

        #predator gains food
        foods_surroundings[ypred, xpred] += prey.value + food_prey * prey.value_coefficient

        #prey dies
        indexes_surroundings[yprey, xprey] = 0
        foods_surroundings[yprey, xprey] = -1


### PERFORM ACTIONS ###
    def movement(self):
        #each actor moves
        """Every actor moves, if possible, to an adjacent unoccupied cell, 
        lower indexes get higher priority, they are faster. Are usually prey."""
        y, x = np.where(self.indexes == 0) #Find all unoccupied cells
        #scramble
        random_indeces = np.random.permutation((len(y)))
        y = y[random_indeces]
        x = x[random_indeces]
        #check surroundings
        for i in range(0, len(y)): #TODO: make this with vectors?
            (y0, x0) = (y[i], x[i])
            #Check that coordinate is still unoccupied
            if self.indexes[y0, x0] == 0: 
                self.check_movement_inorder(x0, y0)
        #reset movement checks
        self.moved = np.zeros((self.n, self.n), dtype=bool)

    def check_movement_inorder(self, x0, y0):
        indexes_surroundings = self.create_surroundings(x0, y0, self.indexes)
        moved_surroundings = self.create_surroundings(x0, y0, self.moved)
        foods_surroundings = self.create_surroundings(x0, y0, self.foods)
        (xmiddle, ymiddle) = self.middle_index(surroundings=indexes_surroundings, x0=x0, y0=y0)
        print((xmiddle, ymiddle))
        print(np.shape(foods_surroundings))
        move = False
        for i in range(1, len(self.actors)):
            if move is False and self.actors[i].moves is True: #check whether the actor is allowed to move
                #Pick out coordinates of lowest nearby indexes
                y, x = np.where(indexes_surroundings == i)
                if len(y) > 0:
                    ystill, xstill = self.not_moved(x, y, moved_surroundings)
                    if len(ystill) > 0:
                        move = True
        #Pick a coordinate at random that will switch with (x0, y0):
        if move: #TODO: find out why this index is zero
            m = len(ystill)
            r = rng.randint(0, m)
            xmove = xstill[r] 
            ymove = ystill[r]
            self.switch(xmiddle, ymiddle, xmove, ymove, indexes_surroundings, foods_surroundings, x0, y0)

    def create_surroundings(self, x0, y0, matrix):
        """Create a matrix displaying the surroundings of (x0, y0) in matrix.
        Note: if we are not at border, we get a 3 by 3 matrix, but at border we may get 2 by 2, or 2 by 3 or 3 by 2"""
        #make sure we are not going out of bounds
        x_left = max(0, x0 - 1)
        x_right = min(x0 + 1, self.n - 1)

        y_up = max(0, y0 - 1)
        y_down = min(y0 + 1, self.n - 1)
        surroundings = matrix[y_up:y_down+1, x_left:x_right+1]
        return surroundings

    def middle_index(self, surroundings, x0, y0):
        """Returns the index in surrounding representing 0 index"""
        shape  = np.shape(surroundings)
        if shape == (3, 3):
            (xmiddle, ymiddle) = (1, 1)
        if shape == (3, 2):
            if x0 == 0:
                (xmiddle, ymiddle) = (0, 1)
            else:
                (xmiddle, ymiddle) = (1, 1)
        if shape == (2, 3):
            if y0 == 0:
                (xmiddle, ymiddle) = (1, 0)
            else:
                (xmiddle, ymiddle) = (1, 1)
        if shape == (2, 2):
            if x0 == 0:
                (xmiddle, ymiddle) = (0, 0)
            else:
                (xmiddle, ymiddle) = (1, 1)
        return (xmiddle, ymiddle)

#TODO change x0, y0 to xmiddle and ymiddle
    def switch(self, xmiddle, ymiddle, xmove, ymove, indexes_surroundings, foods_surroundings, x0, y0):
        """Unoccupied cell in (x0, y0) switches places with actor in (xmove, ymove)"""
        indexes_surroundings[ymove, xmove], indexes_surroundings[ymiddle, xmiddle] = indexes_surroundings[ymiddle, xmiddle], indexes_surroundings[ymove, xmove]
        foods_surroundings[ymove, xmove], foods_surroundings[ymiddle, xmiddle] = foods_surroundings[ymiddle, xmiddle], foods_surroundings[ymove, xmove]

        self.moved[y0, x0] = True

    def not_moved(self, x, y, moved_surroundings):
        """Return arrays containing coordinates in moevd_surroundings that has not moved, 
        out of y and x. """
        xstill = []
        ystill = []
        for i in range(0, len(y)):
            x0 = x[i]
            y0 = y[i]
            if not moved_surroundings[y0, x0]:
                xstill.append(x0)
                ystill.append(y0)
        return np.array(ystill), np.array(xstill)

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
    
    def draw_start(self):
        im = plt.imshow(self.indexes, cmap="tab10", vmin=0, vmax=len(self.actors), origin="lower")
        #create legend
        handles = [
        Patch(color=im.cmap(im.norm(i)), label=name)
        for i, name in enumerate(self.names)]
        plt.xlabel("x")
        plt.ylabel("y")
        plt.legend(handles=handles)
        return im