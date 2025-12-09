"These are the visual objects of an art mural portraying different dog breeds and utilizing data to portray dogs zombie apocalypse survivability rating"

import csv
import pygame



# ================
# CLASSES
# ================

# Parent Class


class Dog:

    """
    Parent class representing a dog with survival attributes and pixelation animation.
    
    Attributes:
        img: pygame surface of the dog image
        x, y: position coordinates on screen
        breed: name of the dog breed
        trainability: training ability score (0-1)
        expectancy: life expectancy in years
        weight: weight in pounds
        survival_score: calculated survival rating (0-1)
        pixlLevel: current pixelation level for animation
    """

    def __init__(self, img, x, y, breed,trainability, expectancy, weight):
            
            self.img = img
            self.x = x
            self.y = y
            self.breed = breed
            self.trainability = trainability
            self.expectancy = expectancy
            self.normalized_expectancy = self.expectancy/19
            self.weight = weight
            self.pixlLevel = 0.1 # starts very pixelated
            self.normalized_weight = self.weight/108
            self.survival_score = (self.normalized_weight + self.normalized_expectancy + trainability) / 3



    def display(self, screen):

        pixelation_factor = self.pixlLevel

        img_width = self.img.get_width()
        img_height = self.img.get_height()

        small_width = int(img_width * pixelation_factor)
        small_height = int(img_height * pixelation_factor)
        small_img = (pygame.transform.scale (self.img, (small_width, small_height)))

        Scale_up = (pygame.transform.scale (small_img, (img_width, img_height)))
            
        screen.blit(Scale_up, (self.x, self.y))


    def update(self):
        if self.survival_score > 0.5:  # survivor
             if self.pixlLevel < self.survival_score:
                    self.pixlLevel += 0.01
        else:  # victim
            pass  # do nothing, stays at 0.1


 # Child Classes

class SurvivorDog(Dog):

    """
    Subclass representing dogs with high survival scores.
    Inherits all methods from Dog class.
    """

    def __init__(self, img, x, y, breed, trainability, expectancy, weight):
        super().__init__(img, x, y, breed, trainability, expectancy, weight)

class VictimDog(Dog):

    """
    Subclass representing dogs with low survival scores.
    Inherits all methods from Dog class.
    """

    def __init__(self, img, x, y, breed, trainability, expectancy, weight):
        super().__init__(img, x, y, breed, trainability, expectancy, weight)


"""
- Tool used: Claude (Anthropic)
- Assistance received:
  * Debugging syntax errors and understanding error messages
  * Explaining OOP concepts (classes, inheritance, __init__, super())
  * Guidance on pygame functions (transform.scale, blit, image loading)
  * Help structuring the project (file organization, main() function)
  * Explaining CSV reading and data type conversion (float, enumerate)
  * Reviewing code structure and suggesting improvements
  * Debugging column index issues with CSV data

- Tool used: Canva (MagicMedia)
- Assistance received:
    * created images of dogs in full tactical gear
  
- Code sections with AI guidance:
  * Dog class structure and inheritance (SurvivorDog, VictimDog)
  * Pixelation animation logic in display() and update() methods
  * CSV data loading and conversion to dog objects
  * Grid positioning calculations
  * Image categorization by weight
  """

 # Claude Conversation: https://claude.ai/share/d121958c-d15d-4f8b-b405-0c8ec48dee7e