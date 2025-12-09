# DogPocalypse: Zombie Apocalypse Dog Survival Visualization

## Concept Description
This data art project visualizes which dog breeds would be most likely to survive a zombie apocalypse. The visualization uses a pixelation effect where dogs with higher survival scores gradually become clearer (less pixelated), while dogs with lower survival scores remain heavily pixelated throughout the animation. The mural arranges hundreds of dogs in a grid, with different dog silhouettes representing small, medium, and large breeds.

## Data Source
- **Dataset**: Dog Breed Characteristics (dogs.csv)
- **Source**: 277 dog breeds with various behavioral and physical traits
- **Columns Used**:
  - Breed name
  - Trainability value (0-1 scale)
  - Maximum life expectancy (years)
  - Maximum weight (pounds)

## Data Mapping Strategy

### Survival Score Calculation
The survival score determines whether a dog is a "survivor" or "victim" in the zombie apocalypse:
```
survival_score = (normalized_weight + normalized_expectancy + trainability) / 3
```

Where:
- **Weight** is normalized to 0-1 scale (max weight in dataset: 108 lbs)
- **Life Expectancy** is normalized to 0-1 scale (max expectancy in dataset: 19 years)
- **Trainability** is already on 0-1 scale

**Rationale**:
- Higher trainability = easier to command in dangerous situations
- Longer life expectancy = healthier, more robust dogs
- Higher weight = stronger, more capable of defense

### Visual Representation
- **Survivors** (survival_score > 0.5): Gradually reveal from fully pixelated to clear
- **Victims** (survival_score ≤ 0.5): Remain heavily pixelated throughout
- **Image Categories**: 
  - Small dogs (< 15 lbs): Small dog silhouette
  - Medium dogs (15-50 lbs): Medium dog silhouette
  - Large dogs (> 50 lbs): Large dog silhouette

### Object-Oriented Design
- **Parent Class**: `Dog` - contains shared attributes and pixelation logic
- **Child Classes**: 
  - `SurvivorDog` - inherits from Dog
  - `VictimDog` - inherits from Dog
- **Inheritance**: Used for extra credit, demonstrates OOP principles

## Instructions to Run

### Requirements
- Python 3.x
- pygame library

### Installation
```bash
pip install pygame
```

### Running the Program
1. Ensure all files are in the same directory:
   - `Taylor_data_art.py` (main file)
   - `visual_objects.py` (class definitions)
   - `dogs.csv` (data file)
   - `smallDog.png`, `mediumDog.png`, `largeDog.png` (images)

2. Run the program:
```bash
python Taylor_data_art.py
```

3. Watch as the mural gradually reveals - survivor dogs become clear while victim dogs stay pixelated

4. Close the window to exit

## Technical Features
- CSV data processing with error handling
- Object-oriented programming with inheritance
- Dynamic grid layout calculation
- Real-time pixelation animation using pygame transformations
- Data-driven visual properties

## AI Assistance
This project was completed with guidance from Claude (Anthropic) for debugging, explaining concepts, and code structure review. See code files for detailed AI assistance documentation.

## Screenshots
[Add your screenshot here]

---
*Created by Jess Taylor for Intro to Programming Final Project*