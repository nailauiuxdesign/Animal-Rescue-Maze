# Animal Rescue Maze

[![Play the Game](https://img.shields.io/badge/PLAY%20THE%20GAME-Launch%20Game-e8871a?style=for-the-badge)](https://codeinplace.stanford.edu/cip6/share/VtgSWTUFxWJYhFjlDUwF)

Guide a lost cub through a maze and safely back home. Collect food, avoid spike
traps, and reach the goal before time runs out.

## Screenshots

### Title Screen

![Animal Rescue Maze title screen](Splash.png)

## Features

- A 15 x 15 maze with randomly placed food and spike traps on each new game.
- A 60-second countdown, score and step counters, and an on-screen directional pad.
- A first-time instruction guide, win and game-over screens, and a replay option.
- A "Level 2 Coming Soon" screen after completing the first level.

## How to Play

1. Select **PLAY GAME** on the title screen.
2. Use **W**, **A**, **S**, **D**, or the **arrow keys** to move. You can also click
   the on-screen directional pad.
3. Collect food and make your way to the **SAFE** goal before the 60-second timer
   expires.

### Scoring

| Action | Points |
| --- | ---: |
| Collect food | +10 each |
| Reach the safe goal | +50 |
| Collect all food | +30 bonus |
| Hit a spike trap | -20 |

The game ends if time runs out or a spike trap reduces your score to zero.

## Run the Game

This project uses the `graphics` module and `Canvas` API provided by the Stanford
Code in Place environment. Run it in an environment where that module is
available:

```bash
python main.py
```

Keep the game's image assets in the same directory as `main.py`; the game loads
them using relative paths. The `screenshots/` folder contains README previews.

## Project Files

| File | Description |
| --- | --- |
| `main.py` | Game loop, maze, controls, scoring, and screens |
| `bg.png` | Maze background |
| `Cubs.png` | Player character |
| `Goal.png` | Safe-home goal |
| `screenshots/gameplay.png` | Gameplay screenshot |
| `screenshots/gameLevelclear.png` | Level 1 completion screen |
| `screenshots/gametimeout.png` | Time-out screen |
| `Splash.png` | Title screen |
| `Score.png` | Win screen background |
| `Lost.png` | Game-over screen background |

## Gameplay Screenshots

### Gameplay

![Animal Rescue Maze gameplay showing the maze, food, traps, and HUD](screenshots/gameplay.png)

### Level 1 Complete

![Animal Rescue Maze Level 1 completion screen](screenshots/gameLevelclear.png)

### Time Out

![Animal Rescue Maze time-out screen](screenshots/gametimeout.png)

## Development

The maze layout, game settings, drawing functions, and input handling are all
defined in `main.py`. The game is designed for the Code in Place graphics
runtime rather than a standalone graphics framework.
