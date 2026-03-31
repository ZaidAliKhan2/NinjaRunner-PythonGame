# NINJA RUNNER

### Video Demo: [Watch Here](https://youtu.be/z0lInsFEyu0)

## Description

Ninja Runner is a 2D endless runner game developed using the Python Pygame library. The project provides a fast-paced, arcade-style experience where the player controls a ninja navigating through a hazardous environment filled with spikes, fire, and flying blades. As a student interested in software development and digital logic, I built this project to practice state management, collision physics, and data persistence in a real-world application.

## Core Functionality

The game operates on a continuous loop where the player must jump over ground obstacles or duck under flying ones. The difficulty scales dynamically based on the player's score; as the ninja survives longer, the scroll speed and obstacle frequency increase, requiring faster reflexes. To make the game feel "complete," I implemented a full UI system including:

- **Main Menu**: A high-tech aesthetic for starting the game or adjusting settings.
- **Settings Panel**: Visual instructions for controls and a toggle for game music.
- **Game Over Screen**: A dedicated state that displays the final score alongside the all-time high score retrieved from local storage.

## File Structure and Purpose

- **project.py**: The primary executable script. It contains the game loop, the event handler for player inputs, and the rendering logic. I chose to keep the core logic with modular functions to allow for testing. The `resource_path()` function ensures the game can be compiled into an .exe later without losing track of assets.
- **test_project.py**: Contains pytest unit tests for the game's core functions including collision detection, difficulty scaling, and high score management.
- **high_score.txt**: A simple text-based database used for data persistence. The game reads from this file at startup and updates it only when a player breaks their previous record.
- **assets/ folder**: A structured directory containing all graphical sprites (running, jumping, sliding, and death animations) and sound effects (jump, death, and background music).
- **requirements.txt**: Lists all Python dependencies required to run the game.

## Design Choices and Challenges

### The "Fairness" Debate

One of the most significant design choices I made was regarding collision detection. Initially, using the standard `get_rect()` method made the game feel frustrating because the ninja's rectangular bounding box included empty space around the character's head and feet. 

To fix this, I implemented **Hitbox Inflation**. By using `rect.inflate(-85, -40)`, I shrunk the actual "deadly" zone of the player. This ensures that a "near miss" feels like a narrow escape rather than an unfair death, which is a key principle in satisfying game design.

### State Management

Another challenge was managing transitions between the menu, the active game, and the death screen. I utilized a string-based state machine (`game_state`). This allowed me to "pause" physics and obstacle movement when the game isn't in the "playing" state, while still allowing the background to render for visual continuity.

### Function Design for Testing

Following CS50 requirements, I extracted key game logic into testable functions:
- `check_collision()`: Validates player-obstacle overlap
- `check_difficulty()`: Returns obstacle speed based on score
- `reset_game()`: Resets all game state variables
- `update_high_score()`: Manages high score persistence

## Technical Specifications

- **Language**: Python 3
- **Library**: Pygame
- **Resolution**: 1280x720 (720p)
- **Frame Rate**: Locked at 60 FPS for consistent physics calculations

## How to Run

1. Ensure you have Python and Pygame installed:
```bash
   pip install -r requirements.txt
```

2. Place all assets in the `assets/` directory relative to the script.

3. Run the game:
```bash
   python project.py
```

4. Run tests:
```bash
   pytest test_project.py
```

## Controls

- **W / Up Arrow**: Jump
- **S / Down Arrow**: Duck/Slide
- **Mouse**: Navigate Menus and Toggle Audio

## Future Enhancements

- Add power-ups (speed boost, invincibility)
- Implement multiple character skins
- Add leaderboard with online sync
- Create additional obstacle types and environmental hazards

---

*This project was created as the final project for CS50's Introduction to Programming with Python.*