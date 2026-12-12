import numpy as np

class Grid:
    def __init__(self, n, actors, nactors, nsteps):
        self.area = np.zeros(n + 1, n + 1) #Matrix containg actors in each entry. Outer borders are empty.
        self.actors = actors #list containing the different actorr
        self.nactor
        self.nsteps = nsteps
        self.n = n

        #matrix containing all the actors, one entry is one coordinate
        #parameters for rules concerning:
        #movement
        #hunting
        #birth
        #start with actors in all squares?, or some empty?

### PLACEMENT FUNCTIONS ###
    #Contain in class?
    def initialize_simple(self):
        """Place all actors, one after another"""
        i = 0
        actor = self.actors[0]
        for x in range(1, self.n):
            for y in range(1, self.n):

                p = 0
                while p <= self.nactor[i]:



    def initialize_random(self):
        """place all the actors randomly on the grid"""
        pass

    def initialize_packs(self):
        """Place all the actors in packs, iterate through the matrix, place first all actors of one type, then so on"""
        pass

### CHECKING OF RULES ###
    def check_birth(self):
        pass

    def check_hunted(self):
        pass

### ANIMATION AND PLOTTING
    def animate(self):
        for i in range(0, self.nsteps):

            