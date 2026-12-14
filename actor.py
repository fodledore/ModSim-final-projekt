import numpy as np

class Actor:
    """Basemodel of actor in predator prey system"""

    #Things to think about:
    #How will herbivores get food? Place actors that are stationary and act as plants?
    #How will actors multiply? Chance of producing offspring if two are adjacent and have enough food?
    def __init__(self, 
                 name,
                 speed = 1,  
                 eats = [], 
                 consume = 0, 
                 foodmax = 0, 
                 food0 = 0, 
                 value = 0, 
                 child_cost = 0):
        self.speed = int(speed) #int containing number of grid spaces that is traversed each tick
        self.eats = eats #list containing names of actors that are food
        self.name = str(name) #String containing the name of the actor

        #Survival parameters
        self.food = food0 #amount of food stored
        self.foodmax = foodmax #maximum amount of food able to be stored
        self.consume = consume #food consumed each tick
        self.nutrition = value #how much food is given to an actor that eats this actor
        self.alive = True #True if alive, False if dead
        self.child_cost = child_cost #amount of food needed to make child