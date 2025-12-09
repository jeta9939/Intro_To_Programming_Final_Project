"This is an art mural portraying different dog breeds and utilizing data to portray dogs zombie apocalypse survivability rating"

import csv
import pygame
from visual_objects import Dog, SurvivorDog, VictimDog
import sys

# ========================================
# CONSTANTS - Define once, use everywhere
# ========================================

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors (RGB format: Red, Green, Blue)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Frame rate
FPS = 60

# Dog grid layout
DOG_SIZE = 40  # Size of each dog image in pixels
DOG_SPACING = 5  # Space between dogs in pixels

# Functions
def load_csv_data(filename):
    """ Load dog breed data from CSV file.
    Args:
        filename (str): Path to CSV file containing dog breed data
    Returns:
        list: List of lists, each containing [breed, trainability, expectancy, weight]  
        
        """
    dogs_list = []

    with open(filename, newline='') as csvfile:
        file = csv.reader(csvfile,delimiter=',')
        next(file) #skip header row

        for row in file:
            breed = row[0]
            trainability = row[17]
            expectancy = row[9]
            weight = row[7]

            # Create a list with dog data
            dog_data = [breed, trainability, expectancy, weight]

            # Add it to the main list
            dogs_list.append(dog_data)

    return dogs_list


def main():
    # Everything from pygame.init() down to pygame.quit() goes here indent all one level.
    """
    Main game loop that initializes pygame, loads data, creates dog objects,
    and runs the visualization with gradual pixelation reveal animation.
    """
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    #all game loop code

    pygame.display.set_caption("DogPocolypse")

    # Set up the clock for controlling frame rate
    clock = pygame.time.Clock()

    # Load CSV data
    dog_data = load_csv_data("dogs.csv")

    # Load dog image
    small_dog_img = pygame.image.load("smallDog.png")
    medium_dog_img = pygame.image.load("mediumDog.png")
    large_dog_img = pygame.image.load("largeDog.png")

    # create empty list to store dog objects
    dogs = []

    # Loop through dog data and create dog objects
    for index, dog in enumerate(dog_data):
        # Extract values from the list
        breed = dog[0]
        trainability = dog[1]
        expectancy = dog[2]
        weight = dog[3]
        
        # Check if any values are empty - if so, skip this dog
        if trainability == '' or expectancy == '' or weight == '':
            continue  # Skip to next dog
        
        # Convert strings to numbers
        trainability = float(trainability)
        expectancy = float(expectancy)
        weight = float(weight)

        # Choose image based on weight category
        if weight < 15:
            dog_img = small_dog_img
        elif weight < 50:
            dog_img = medium_dog_img
        else:
            dog_img = large_dog_img

        # Calculate grid position
        dogs_per_row = SCREEN_WIDTH // (DOG_SIZE + DOG_SPACING)  # How many fit across
        col = index % dogs_per_row  # Which column (0, 1, 2, ...)
        row = index // dogs_per_row  # Which row (0, 1, 2, ...)
        x = col * (DOG_SIZE + DOG_SPACING)  # X position in pixels
        y = row * (DOG_SIZE + DOG_SPACING)  # Y position in pixels

        # Calculate survival score to determine survivor vs victim
        normalized_weight = weight / 108
        normalized_expectancy = expectancy / 19
        survival_score = (normalized_weight + normalized_expectancy + trainability) / 3

        # Scale the image to the right size
        scaled_img = pygame.transform.scale(dog_img, (DOG_SIZE, DOG_SIZE))

        # Create the appropriate dog object based on survival score
        if survival_score > 0.5:
            # Create SurvivorDog
            new_dog = SurvivorDog(scaled_img, x, y, breed, trainability, expectancy, weight)
        else:
            # Create VictimDog
            new_dog = VictimDog(scaled_img, x, y, breed, trainability, expectancy, weight)

        # Add to dogs list
        dogs.append(new_dog)


    # ========================================
    # GAME VARIABLES - Store game state
    # ========================================

    # Add your game variables here (positions, scores, etc.)


    # ========================================
    # GAME CLASSES - Define game objects
    # ========================================

    # Add your classes here (Player, Enemy, Item, etc.)


    # ========================================
    # GAME FUNCTIONS - Helper functions
    # ========================================

    # Add your functions here (collision detection, score updates, etc.)


    # ========================================
    # MAIN GAME LOOP
    # ========================================

    running = True
    while running:
        
        # ----------------------------------------
        # 1. EVENT HANDLING
        # ----------------------------------------
        # Process user inputs (keyboard, mouse, window events)
        
        for event in pygame.event.get():
            # Check if user wants to quit
            if event.type == pygame.QUIT:
                running = False
            
            # Handle other events here (key presses, mouse clicks, etc.)
        
        
        # ----------------------------------------
        # 2. GAME LOGIC
        # ----------------------------------------
        # Update game state (move objects, check collisions, update scores)
        
        # Update all dogs (gradual pixelation reveal)
        for dog in dogs:
            dog.update()
        
        
        # ----------------------------------------
        # 3. DRAWING
        # ----------------------------------------
        # Render everything to the screen
        
        # Clear the screen
        screen.fill(WHITE)
        
        # Draw all dogs
        for dog in dogs:
            dog.display(screen)
        
        # Update the display
        pygame.display.flip()
        
        
        # ----------------------------------------
        # 4. FRAME RATE
        # ----------------------------------------
        # Control how fast the game runs
        clock.tick(FPS)


    # ========================================
    # CLEANUP - End the game properly
    # ========================================
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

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