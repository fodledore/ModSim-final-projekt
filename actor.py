import numpy as np

class Actor:
    """Basemodel of actor in predator prey system"""

    #Things to think about:
    #How will herbivores get food? Place actors that are stationary and act as plants?
    #How will actors multiply? Chance of producing offspring if two are adjacent and have enough food?
    def __init__(self, 
                 speed = 1, 
                 enemies = [], 
                 eats = [], 
                 consume, 
                 foodmax, 
                 food0, 
                 value, 
                 child_cost):
        self.speed = int(speed) #int containing number of grid spaces that is traversed each tick
        self.enemies = enemies #list containing names of actors that are enemies
        self.eats = eats #list containing names of actors that are food
        self.name = str(self) #String containing the name of the actor

        #Survival parameters
        self.food = food0 #amount of food stored
        self.foodmax = foodmax #maximum amount of food able to be stored
        self.consume = consume #food consumed each tick
        self.nutrition = value #how much food is given to an actor that eats this actor
        self.alive = True #True if alive, False if dead
        self.child_cost = child_cost #amount of food needed to make child