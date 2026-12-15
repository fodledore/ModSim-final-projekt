import numpy as np

class Actor:
    """Basemodel of actor in predator prey system"""

    #Things to think about:
    #How will herbivores get food? Place actors that are stationary and act as plants?
    #How will actors multiply? Chance of producing offspring if two are adjacent and have enough food?
    def __init__(self, 
                 name="NoName",
                 moves = True,  
                 prey = [], 
                 consumes = 0,  
                 birth_food = 1, 
                 value = 0, 
                 value_coefficient = 1,
                 child_cost = 0):
        
        self.moves = moves #bool containing whether this actor moves or not
        self.prey = prey #list containing indexes of actors that are food, NEVER contains 0
        self.name = str(name) #String containing the name of the actor

        #Survival parameters
        self.birth_food = birth_food #amount of food stored in newborn actor
        # self.foodmax = foodmax #maximum amount of food able to be stored
        self.consumes = consumes #food consumed each tick
        self.value = value #how much food is given to an actor that eats this actor
        self.value_coefficient = value_coefficient
        self.child_cost = child_cost #amount of food needed to make child