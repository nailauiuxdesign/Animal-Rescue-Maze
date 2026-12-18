# Animal Rescue Maze

<p align="center">
  <a href="https://codeinplace.stanford.edu/cip6/share/VtgSWTUFxWJYhFjlDUwF">
    <img src="https://img.shields.io/badge/PLAY%20THE%20GAME-Launch%20Game-e8871a?style=for-the-badge" alt="Play the Game">
  </a>
</p>

## Introduction

For my final project in the **Stanford Code in Place Python course**, I built
**Animal Rescue Maze**, a timed puzzle game where you guide a lost cub through a
forest maze and back to its safe home.

You have 60 seconds to find the exit. Collect 15 randomly placed food items
(+10 points each), avoid five randomly placed spike traps (-20 points each), and
reach home for +50 points. Collecting all the food earns an extra 30 points.
Move with WASD, the arrow keys, or the on-screen control pad. The HUD tracks
your score, steps, and remaining time; the timer turns red in its final 10
seconds.

Food and traps are randomized each round. Only Level 1 is playable now; after
winning, the game shows a Level 2 preview. Planned ideas for Level 2 include a
larger maze, more traps, a choice of cub, and a shorter time limit.

## Title

<p align="center">
  <img src="screenshots/title.png" alt="Animal Rescue Maze title screen">
</p>

The opening screen introduces the game. Selecting **PLAY GAME** opens the
instruction guide before the first run.

## Features

- A 15 x 15 maze with randomly placed food and spike traps on each new game.
- A 60-second countdown that turns red in its final 10 seconds, score and step
  counters, and an on-screen directional pad.
- A first-time instruction guide, win and game-over screens, and a replay option.
- A Level 2 preview screen; the next level is not playable yet.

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
Code in Place environment. From the project root, run it in an environment where
that module is available:

```bash
python main.py
```

The game's runtime image assets are in `assets/`, and `main.py` loads them from
there. The separate `screenshots/` folder contains README previews.

## Project Files

| File | Description |
| --- | --- |
| `main.py` | Application entry point and main game loop |
| `game_config.py` | Maze layout, settings, colors, and asset paths |
| `game_state.py` | Game-state initialization, random placements, and movement helpers |
| `rendering.py` | Title, guide, gameplay, HUD, and end-screen drawing |
| `assets/bg.png` | Maze background |
| `assets/Cubs.png` | Player character |
| `assets/Goal.png` | Safe-home goal |
| `assets/Splash.png` | Game splash screen |
| `assets/Score.png` | Win screen background |
| `assets/Lost.png` | Game-over screen background |
| `screenshots/title.png` | Title screen preview |
| `screenshots/play.png` | Play screen preview |
| `screenshots/gameplay.png` | Gameplay screenshot |
| `screenshots/gameLevelclear.png` | Level 1 completion screen |
| `screenshots/gametimeout.png` | Time-out screen |
| `screenshots/gamehitspike.png` | Spike-hit game-over screen |
| `screenshots/gamelevel2.png` | Level 2 preview screen |

## Game Play Screenshots

### Play Screen

<p align="center">
  <img src="screenshots/play.png" alt="Animal Rescue Maze play screen with the game objective and Play Game button">
</p>

This screen introduces the rescue objective and provides the **PLAY GAME**
button to begin.

### Game Play

<p align="center">
  <img src="screenshots/gameplay.png" alt="Animal Rescue Maze gameplay showing the maze, food, traps, and HUD">
</p>

The active maze view shows the cub, food, spike traps, safe-home goal, and HUD.
The HUD tracks the remaining food, timer, score, and steps; the directional pad
is available alongside keyboard controls.

### Level 1 Complete

<p align="center">
  <img src="screenshots/gameLevelclear.png" alt="Animal Rescue Maze Level 1 completion screen">
</p>

The completion screen summarizes the score, time, and food collected. It also
shows the goal bonus and the extra bonus for collecting all the food.

### Time Out

<p align="center">
  <img src="screenshots/gametimeout.png" alt="Animal Rescue Maze time-out screen">
</p>

If the 60-second timer expires before the cub reaches home, this screen shows
the final run details and offers a replay.

### Spike Hit

<p align="center">
  <img src="screenshots/gamehitspike.png" alt="Animal Rescue Maze spike-hit game-over screen">
</p>

This screen displays the spike-hit message, score, food collected, and replay
button.

### Level 2 Preview

<p align="center">
  <img src="screenshots/gamelevel2.png" alt="Animal Rescue Maze Level 2 coming-soon screen">
</p>

After Level 1, this preview announces that Level 2 is coming soon. The ideas
described above are planned additions; they are not playable in the current
version.

## Development

The game is written in Python using the `Canvas` API from the Code in Place
`graphics` library; it does not use a separate game engine. The code is split by
responsibility: `game_config.py` stores shared settings, `game_state.py`
initializes and updates game data, and `rendering.py` draws the screens and
controls. `main.py` coordinates input, movement, collisions, the timer, score,
and transitions between screens. Canvas shapes and text are combined with PNG
assets to draw the game.
